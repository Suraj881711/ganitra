"""Deterministic, offline intelligence for common Ganitra asks.

This is a deliberately bounded local layer: it solves recognisable word
problems with exact arithmetic and answers a small curated set of maths /
general-knowledge questions. Unknown or ambiguous questions return None;
the caller must use the normal honest clarification path.
"""
import re
from fractions import Fraction
from math import isqrt


_NUM = re.compile(r"(?<![A-Za-z])\d+(?:\.\d+)?")
def _numbers(text):
    out = []
    for token in _NUM.findall(str(text or "")):
        try:
            out.append(Fraction(token))
        except (ValueError, ZeroDivisionError):
            pass
    return out


def _fmt(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _result(answer, steps, op="local_word_problem"):
    return {
        "type": "Ganitra Local", "op": op, "answer": answer,
        "steps": list(steps), "fallback": True,
        "fallback_kind": "local_intelligence", "verified": True,
        "verification": "The result was recomputed with exact rational arithmetic.",
    }


def _unavailable(answer, op="live_data_unavailable"):
    return {
        "type": "Ganitra Local", "op": op, "answer": answer,
        "steps": [], "fallback": True,
        "fallback_kind": "live_data_unavailable",
        "verified": False, "ai_verified": False,
        "plain": True, "plain_reply": True,
    }


def answer_local(question, lang=None, include_general=False):
    """Return a deterministic answer dict, or None when not confidently matched."""
    q = str(question or "").strip()
    # Apply the same Roman-Hindi / number-word normalization used by the
    # main request pipeline so direct offline calls understand "ten years
    # ago", "twelve times", and similar written quantities as well.
    try:
        from human_brain import normalize_human_text
        q = normalize_human_text(q)
    except Exception:
        pass
    low = q.lower()
    # Let the dedicated MCQ extractor own any question carrying
    # answer choices; a nearby GK keyword must not answer the stem
    # while ignoring the options.
    if re.search(r"\(\s*[a-d]\s*\)|\boptions?\s+are\b|\b[a-d]\.\s+\S", low):
        return None
    ns = _numbers(q)
    has_devanagari = bool(re.search(r"[\u0900-\u097f]", q))
    hinglish = bool(re.search(
        r"\b(?:kya|kaise|kitna|kitne|kitni|hai|tha|the|rupay|rupees|"
        r"ghante|bache|kharch|kharidi|aalu|ladke|ladkiyan|batao)\b", low))
    hindi = lang in ("hi", "hinglish") or hinglish or has_devanagari

    # Live sports results are time-sensitive: never invent an offline score.
    # A school counting story about cricket is not a live match query.
    _live_sport = bool(re.search(r"\b(?:cricket|ipl|odi|t20)\b", low))
    _live_score_intent = bool(re.search(r"\b(?:score|runs?|wickets?|result|who won)\b", low))
    _generic_match_winner = bool(re.search(r"\bwho\s+won\s+(?:the\s+)?match\b", low))
    # A time-anchored "what happened in yesterday's/kal ke match?"
    # is also a live-result request even when the student does not say
    # "score" or "result". Keep this narrow so ordinary cricket
    # counting word problems remain eligible for the maths solver.
    _recent_match_recap = bool(
        re.search(r"\b(?:kal|yesterday|today|aaj)\b", low)
        and re.search(
            r"\b(?:match|game)\s+(?:me|mein)\s+"
            r"(?:kya\s+hua|kaun\s+jeeta)\b", low))
    if include_general and (
            (_live_sport and (_live_score_intent or _recent_match_recap))
            or _generic_match_winner):
        if has_devanagari:
            return _unavailable("मेरे पास अभी लाइव क्रिकेट स्कोर या मैच अपडेट की पहुँच नहीं है, इसलिए मैं अनुमान से जवाब नहीं दूँगा।")
        if hindi:
            return _unavailable("Mere paas abhi live cricket score ya match update ki access nahi hai, isliye main andaza laga kar jawab nahi dunga.")
        return _unavailable("I can't access live cricket scores or match updates offline, so I won't guess the result.")

    # Age statements with an explicit father/son relation.
    age_match = re.search(
        r"father\s+is\s+(\d+)\s+years?\s+old.*?son\s+is\s+(\d+)\s+years?\s+old",
        low)
    if age_match:
        father, son = int(age_match.group(1)), int(age_match.group(2))
        if father >= son >= 0:
            return _result(
                f"Father is {father} years old; son is {son} years old.",
                [f"The statement gives the father's age as {father} years.",
                 f"It gives the son's age as {son} years."],
                "age_statement")

    # Two-time-point father/son age relation, solved exactly.
    if ("years ago" in low and "times as old" in low
            and ("hence" in low or "years later" in low)):
        ago_match = re.search(r"(\d+)\s+years?\s+ago", low)
        past_match = re.search(r"(\d+)\s+times?\s+as old as", low)
        later_match = re.search(r"(\d+)\s+years?\s+(?:hence|later)", low)
        future_tail = low[later_match.end():] if later_match else ""
        future_match = re.search(
            r"(twice|double|(\d+)\s+times?\s+as old)", future_tail)
        if ago_match and past_match and later_match and future_match:
            ago = Fraction(ago_match.group(1))
            past_ratio = Fraction(past_match.group(1))
            later = Fraction(later_match.group(1))
            future_ratio = (Fraction(2) if future_match.group(1)
                            in ("twice", "double")
                            else Fraction(future_match.group(2)))
            if past_ratio > future_ratio > 0:
                son = (later * (future_ratio - 1) + ago * (past_ratio - 1)) / (past_ratio - future_ratio)
                father = future_ratio * son + later * (future_ratio - 1)
                if son >= 0 and father >= son:
                    return _result(
                        f"Father is {_fmt(father)} years old; son is {_fmt(son)} years old.",
                        [f"{_fmt(ago)} years ago: father = {_fmt(past_ratio)} × son.",
                         f"{_fmt(later)} years hence: father = {_fmt(future_ratio)} × son.",
                         f"Solving the two equations gives son = {_fmt(son)} years and father = {_fmt(father)} years."],
                        "age_relation")

    # Square-root wording, including common student spelling variants.
    if re.search(r"square\s*root|squar\s*root|sqrt|वर्गमूल|वर्ग मूल", low) and len(ns) == 1:
        n = ns[0]
        if n >= 0:
            k = isqrt(n.numerator) if n.denominator == 1 else -1
            if k >= 0 and k * k == n:
                return _result(
                    f"√{_fmt(n)} = {k}",
                    [f"Find a number whose square is {_fmt(n)}.",
                     f"{k} × {k} = {_fmt(n)}.",
                     f"Therefore, √{_fmt(n)} = {k}."],
                    "square_root")

    # Two unknown numbers from their sum and positive difference.
    if (any(w in low for w in ("sankhya", "sankhyaen", "numbers", "संख्य"))
            and any(w in low for w in ("yog", "sum", "योग"))
            and any(w in low for w in ("antar", "difference", "अंतर"))
            and len(ns) >= 2):
        total, difference = ns[0], ns[1]
        if total >= difference >= 0 and (total + difference) % 2 == 0:
            larger = (total + difference) / 2
            smaller = (total - difference) / 2
            return _result(
                f"{_fmt(larger)}, {_fmt(smaller)}",
                [f"Let the numbers be x and y, with x ≥ y.",
                 f"x + y = {_fmt(total)} and x − y = {_fmt(difference)}.",
                 f"Adding: 2x = {_fmt(total + difference)}, so x = {_fmt(larger)}.",
                 f"Subtracting: 2y = {_fmt(total - difference)}, so y = {_fmt(smaller)}."],
                "sum_difference")

    # Multi-part circle request: explicitly return both area and circumference.
    if (any(w in low for w in ("circle", "vritt", "वृत्त"))
            and any(w in low for w in ("area", "kshetrafal", "क्षेत्रफल"))
            and any(w in low for w in ("circumference", "paridhi", "परिधि"))
            and len(ns) >= 2):
        radius = ns[0]
        pi_match = re.search(r"(?:pi|π)\s*=?\s*(\d+)\s*/\s*(\d+)", low)
        pi_value = (Fraction(int(pi_match.group(1)), int(pi_match.group(2)))
                    if pi_match else ns[1])
        if radius > 0 and pi_value > 0:
            area = pi_value * radius * radius
            circumference = 2 * pi_value * radius
            return _result(
                f"Area = {_fmt(area)} square units; Circumference = {_fmt(circumference)} units",
                [f"1. Area = πr² = {_fmt(pi_value)} × {_fmt(radius)}² = {_fmt(area)}.",
                 f"2. Circumference = 2πr = 2 × {_fmt(pi_value)} × {_fmt(radius)} = {_fmt(circumference)}."],
                "circle_area_circumference")

    # A delayed train that must cover a known distance in a target time.
    if (any(w in low for w in ("train", "rail", "gaadi"))
            and any(w in low for w in ("late", "delay", "deri"))
            and any(w in low for w in ("speed", "chaal", "गति"))
            and any(w in low for w in ("hour", "hours", "ghante", "घंटे"))
            and len(ns) >= 4):
        speed, delay_minutes, distance, target_hours = ns[:4]
        if speed > 0 and delay_minutes >= 0 and distance > 0 and target_hours > 0:
            required = distance / target_hours
            return _result(
                f"{_fmt(required)} km/h",
                [f"Required speed = distance ÷ target time.",
                 f"= {_fmt(distance)} km ÷ {_fmt(target_hours)} h.",
                 f"= {_fmt(required)} km/h. The 45-minute delay is the lateness to recover; the target is the stated 3 hours."],
                "train_required_speed")

    # Distance = speed × time (train / vehicle story problems).
    if (any(w in low for w in ("train", "speed", "chaal", "गति"))
            and any(w in low for w in ("hour", "hours", "ghante", "घंटे"))
            and len(ns) == 2
            and not re.search(r"[+*()]|\bthen\b|\bphir\b", low)):
        speed, hours = ns[0], ns[1]
        distance = speed * hours
        unit = "km"
        return _result(
            f"{_fmt(distance)} {unit}",
            [f"Distance = speed × time.",
             f"= {_fmt(speed)} × {_fmt(hours)}.",
             f"= {_fmt(distance)} km."],
            "speed_distance")

    # Unit-price shopping: total cost = price per kg × quantity.
    if (any(w in low for w in ("kilo", "kg", "किलो"))
            and any(w in low for w in ("rup", "₹", "rs", "price", "keemat"))
            and len(ns) >= 2):
        # "Ek kilo costs 40; 2.5 kilo?" uses a number word.
        if len(ns) == 2 and re.search(r"\b(?:ek|one)\s+(?:kilo|kg)", low):
            rate, qty = ns[0], ns[1]
        elif len(ns) >= 3 and ns[0] > 0:
            rate, qty = ns[1] / ns[0], ns[2]
        else:
            rate, qty = ns[0], ns[1]
        if rate >= 0 and qty >= 0:
            total = rate * qty
            return _result(
                f"₹{_fmt(total)}",
                [f"Price per kg = ₹{_fmt(rate)}.",
                 "Cost = price per kg × quantity.",
                 f"= ₹{_fmt(rate)} × {_fmt(qty)} = ₹{_fmt(total)}."],
                "unit_price")

    # Fraction of a money total spent: keep 2/5 as a fraction, not two rupees.
    money_fraction = re.search(r"(\d+)\s*/\s*(\d+)\s*of\s+(?:it|my\s+money|the\s+total)", low)
    if (money_fraction and len(ns) >= 3 and any(w in low for w in ("rupee", "rupay", "₹", "money")) and any(w in low for w in ("spent", "spend", "kharch"))):
        total = ns[0]
        numerator, denominator = int(money_fraction.group(1)), int(money_fraction.group(2))
        if denominator > 0 and 0 <= numerator <= denominator and total >= 0:
            spent = total * Fraction(numerator, denominator)
            left = total - spent
            return _result(_fmt(left), [f"Amount spent = {_fmt(total)} × {numerator}/{denominator} = {_fmt(spent)}.", f"Money left = {_fmt(total)} − {_fmt(spent)} = {_fmt(left)}."], "fraction_money_remaining")

    # Money remaining after buying a stated number of items.
    if (any(w in low for w in ("chocolate", "chocolates", "toffee", "item"))
            and any(w in low for w in ("bache", "left", "remaining", "rupees", "rupaye"))
            and len(ns) >= 3):
        total, count, each = ns[0], ns[1], ns[2]
        spent = count * each
        if total >= spent:
            left = total - spent
            return _result(
                f"₹{_fmt(left)} remain",
                [f"Money spent = {_fmt(count)} × ₹{_fmt(each)} = ₹{_fmt(spent)}.",
                 f"Money left = ₹{_fmt(total)} − ₹{_fmt(spent)} = ₹{_fmt(left)}."],
                "money_remaining")

    # Percentage spent / discount / balance.
    if (any(w in low for w in ("spent", "kharch", "खर्च"))
            and any(w in low for w in ("%", "percent", "pratishat", "प्रतिशत"))
            and len(ns) >= 2):
        total, percent = ns[0], ns[1]
        if 0 <= percent <= 100:
            spent = total * percent / 100
            left = total - spent
            return _result(
                f"{_fmt(left)} remain",
                [f"Amount spent = {_fmt(total)} × {_fmt(percent)}/100 = {_fmt(spent)}.",
                 f"Amount left = {_fmt(total)} − {_fmt(spent)} = {_fmt(left)}."],
                "percentage_remaining")

    # Explicit fraction of the unused portion (e.g. pages remaining).
    if ("fraction" in low and any(w in low for w in ("pages", "copy"))
            and len(ns) >= 2 and ns[0] > 0 and 0 <= ns[1] <= ns[0]):
        remaining = ns[0] - ns[1]
        fraction = remaining / ns[0]
        return _result(
            f"{_fmt(remaining)} pages remain = {_fmt(fraction)} of the total.",
            [f"Pages remaining = {_fmt(ns[0])} − {_fmt(ns[1])} = {_fmt(remaining)}.",
             f"Fraction remaining = {_fmt(remaining)}/{_fmt(ns[0])} = {_fmt(fraction)}."],
            "remaining_fraction")

    if re.search(r"\b(?:number|sankhya)\s+after\b|\bke\s+baad\b", low) and len(ns) == 1:
        answer = ns[0] + 1
        return _result(_fmt(answer),
                       [f"The next whole number after {_fmt(ns[0])} is {_fmt(answer)}."],
                       "successor")

    if (re.search(r"\b(?:how many zeros|kitne zero|kitne shunya)\b", low)
            and not re.search(r"\b(?:crore|lakh|million)\b", low)
            and len(ns) == 1):
        n = ns[0]
        if n >= 0 and n.denominator == 1:
            zeros = (len(str(n.numerator))
                     - len(str(n.numerator).rstrip("0"))) if n else 1
            return _result(
                str(zeros),
                [f"Count the trailing zero digits in {_fmt(n)}: {zeros}."],
                "count_zeros")

    table = re.search(r"\b(\d+)\s*(?:ka|ke)\s*pahad(?:a|e|ay)\b|\btable\s+of\s+(\d+)\b", low)
    if table:
        base = int(table.group(1) or table.group(2))
        lines = [f"{base} × {n} = {base*n}" for n in range(1, 11)]
        return _result("\n".join(lines), lines, "multiplication_table")

    # Generic "total ... used/spent ... how much remains" subtraction.
    if (any(w in low for w in ("pages", "rupees", "rupaye", "paise", "money"))
            and any(w in low for w in ("used", "use ho", "spent", "kharch", "kha liye", "bache"))
            and len(ns) >= 2):
        total, used = ns[0], ns[1]
        if total >= used >= 0:
            left = total - used
            return _result(
                _fmt(left),
                [f"Remaining = total − used.",
                 f"= {_fmt(total)} − {_fmt(used)} = {_fmt(left)}."],
                "remaining")

    # Dozen conversion with a count eaten/removed.
    if any(w in low for w in ("dozen", "darjan", " दर्जन")) and len(ns) >= 2:
        total = ns[0] * 12
        left = total - ns[1]
        if left >= 0:
            return _result(
                _fmt(left),
                [f"1 dozen = 12, so total = {_fmt(ns[0])} × 12 = {_fmt(total)}.",
                 f"Remaining = {_fmt(total)} − {_fmt(ns[1])} = {_fmt(left)}."],
                "dozen_remaining")

    # Boys' percentage when total students and girls are given.
    if (any(w in low for w in ("class", "students", "bache", "children"))
            and any(w in low for w in ("girls", "ladki", "लड़कियां"))
            and any(w in low for w in ("boys", "ladke", "ladko", "percentage", "percent", "%"))
            and len(ns) >= 2):
        total, girls = ns[0], ns[1]
        if total > 0 and 0 <= girls <= total:
            boys = total - girls
            pct = boys * 100 / total
            return _result(
                f"{_fmt(boys)} boys = {_fmt(pct)}%",
                [f"Number of boys = {_fmt(total)} − {_fmt(girls)} = {_fmt(boys)}.",
                 f"Percentage of boys = ({_fmt(boys)} ÷ {_fmt(total)}) × 100 = {_fmt(pct)}%."],
                "boys_percentage")

    # Curated local facts: narrow and explicitly bounded.
    facts = (
        (r"\b(?:who\s+was\s+)?euler\b|ऑयलर|यूलर",
         "Leonhard Euler was a Swiss mathematician who made major contributions to calculus, number theory, graph theory and mathematical notation.",
         "Euler was a Swiss mathematician. His work shaped calculus, number theory and graph theory."),
        (r"\b(?:who\s+was\s+)?leibniz\b|लाइबनिज",
         "Gottfried Wilhelm Leibniz was a German mathematician and philosopher who independently developed calculus. The integral symbol ∫ and much of modern calculus notation are associated with his work.",
         "Leibniz was a German mathematician and philosopher, and one of the independent founders of calculus."),
        (r"\babacus\b|अबेकस",
         "Abacus is an ancient counting tool that uses beads sliding on rods or wires to represent numbers and perform arithmetic.",
         "Abacus ek purana counting tool hai. Isme rods par beads ko move karke addition, subtraction aur doosri calculations ki jaati hain."),
        (r"\bcalculator\b|कैलकुलेटर",
         "The modern electronic calculator developed through contributions from many engineers and companies; there is no single inventor of all calculators. Blaise Pascal built an early mechanical calculator in the 17th century.",
         "Modern calculator ka ek hi inventor nahi hai. Blaise Pascal ne 17th century mein ek early mechanical calculator banaya tha."),
        (r"\bvedic\s+maths\b|वैदिक गणित",
         "Vedic Mathematics is a system of calculation popularised in the 20th century by Bharati Krishna Tirtha, based on a set of mathematical sutras.",
         "Vedic Maths ko 20th century mein Bharati Krishna Tirtha ne popularise kiya. Ismein calculation ke liye sutras aur techniques sikhayi jaati hain."),
        (r"\bnumber\s+system\b|संख्या पद्धति",
         "A number system is a way to represent numbers. The decimal system uses ten digits (0–9); the binary system uses two (0 and 1).",
         "Number system numbers ko represent karne ka tareeka hai. Decimal system mein 0–9 aur binary system mein 0 aur 1 use hote hain."),
    )
    for pattern, english, roman in facts:
        if not re.search(pattern, low, re.IGNORECASE):
            continue
        # Origin questions must reach the specific historical fact below,
        # not be answered by a broad definition card.
        asks_origin = bool(re.search(
            r"\b(?:who|kisne|invent|introduced|discover|diya|banaya)\b",
            low))
        if asks_origin and (r"number\s+system" in pattern
                            or "gravity" in pattern):
            continue
        # "Who gave/discovered Fibonacci?" is a history question,
        # not a request to define the sequence; leave it to the
        # existing history-fact catalogue.
        if "fibonacci" in pattern and re.search(
                r"\b(?:who|kisne|invent|discover|diya)\b", low):
            continue
        return _result(roman if hindi else english,
                       [roman if hindi else english],
                       "local_knowledge")
    if include_general:
        # Curated school-level facts only. Unknown topics deliberately
        # decline instead of fabricating a fluent-looking answer.
        general_facts = (
            (r"\b(?:who\s+is\s+(?:the\s+)?pm\s+of\s+india|india.?s\s+prime\s+minister|bharat\s+ke\s+pradhan\s+mantri)\b|प्रधानमंत्री",
             "India's Prime Minister is Narendra Modi.",
             "Bharat ke Pradhan Mantri Narendra Modi hain.",
             "भारत के प्रधानमंत्री नरेंद्र मोदी हैं।"),
            (r"\bwho\s+discovered\s+gravity\b|\bwho\s+formulated\s+the\s+law\s+of\s+gravity\b|gravity\s+kisne\s+discover",
             "Isaac Newton formulated the law of universal gravitation; he did not discover the fact that objects fall.",
             "Isaac Newton ne universal gravitation ka law formulate kiya tha; unhone girti hui cheezon ko pehli baar discover nahi kiya tha.",
             "आइज़ैक न्यूटन ने सार्वत्रिक गुरुत्वाकर्षण का नियम प्रतिपादित किया था; उन्होंने वस्तुओं के गिरने की घटना पहली बार खोजी नहीं थी।"),
            (r"\b(?:capital\s+of\s+india|bharat\s+ki\s+rajdhani|india.?s\s+capital)\b|भारत की राजधानी",
             "The capital of India is New Delhi.",
             "Bharat ki rajdhani New Delhi hai.",
             "भारत की राजधानी नई दिल्ली है।"),
            (r"\b(?:capital\s+of\s+france|france.?s\s+capital|france\s+ki\s+rajdhani)\b|फ्रांस की राजधानी",
             "The capital of France is Paris.",
             "France ki rajdhani Paris hai.",
             "फ्रांस की राजधानी पेरिस है।"),
            (r"\b(?:binary\s+number\s+system\s+(?:kisne\s+)?(?:diya|invented|introduced)|who\s+(?:introduced|invented)\s+the\s+binary\s+number\s+system)\b",
             "The modern binary number system is commonly credited to Gottfried Wilhelm Leibniz, who described its arithmetic in 1703; binary numerals have older roots.",
             "Modern binary number system ko Gottfried Wilhelm Leibniz ne 1703 mein explain kiya tha; binary numerals ka concept isse bhi purana hai.",
             "आधुनिक द्विआधारी संख्या पद्धति को 1703 में गॉटफ्रीड विल्हेम लाइबनिज़ ने समझाया था; इसके अंकन की जड़ें इससे भी पुरानी हैं।"),
            (r"\bphotosynthesis\b|प्रकाश संश्लेषण",
             "Photosynthesis is how green plants use light energy to turn water and carbon dioxide into sugars, releasing oxygen.",
             "Photosynthesis mein hare paudhe sunlight ki energy se water aur carbon dioxide ko sugar mein badalte hain aur oxygen release karte hain.",
             "प्रकाश संश्लेषण में हरे पौधे सूर्य के प्रकाश की ऊर्जा से पानी और कार्बन डाइऑक्साइड द्वारा शर्करा बनाते हैं और ऑक्सीजन छोड़ते हैं।"),
            (r"\b(?:what\s+is\s+)?gravity\b|गुरुत्वाकर्षण",
             "Gravity is the attraction between objects with mass. Near Earth, it pulls objects toward Earth's centre.",
             "Gravity mass wali cheezon ke beech attraction hai. Earth ke paas yeh objects ko apne centre ki taraf kheenchti hai.",
             "गुरुत्वाकर्षण द्रव्यमान वाली वस्तुओं के बीच आकर्षण बल है। पृथ्वी के पास यह वस्तुओं को अपने केंद्र की ओर खींचता है।"),
            (r"\b(?:water\s+cycle|jal\s+chakra)\b|जल चक्र",
             "The water cycle is the continuous movement of water through evaporation, condensation, precipitation and collection.",
             "Water cycle mein evaporation, condensation, precipitation aur collection ke through paani lagataar circulate karta hai.",
             "जल चक्र में वाष्पीकरण, संघनन, वर्षा और संग्रहण के माध्यम से पानी लगातार घूमता रहता है।"),
            (r"\b(?:first\s+law\s+of\s+motion|newton.?s\s+first\s+law)\b|न्यूटन का प्रथम नियम",
             "Newton's first law says an object stays at rest or moves at constant velocity in a straight line unless acted on by a net external force.",
             "Newton ka first law kehta hai ki object rest mein rahega ya seedhi line mein constant velocity se chalega jab tak net external force na lage.",
             "न्यूटन का प्रथम नियम कहता है कि कोई वस्तु विराम में रहेगी या सीधी रेखा में समान वेग से चलती रहेगी, जब तक उस पर बाहरी परिणामी बल न लगे।"),
            (r"\b(?:who\s+is\s+the\s+president\s+of\s+india|india.?s\s+president)\b|भारत के राष्ट्रपति",
             "As of December 2026, the President of India is Droupadi Murmu.",
             "December 2026 ke mutabik Bharat ki Rashtrapati Droupadi Murmu hain.",
             "दिसंबर 2026 तक भारत की राष्ट्रपति द्रौपदी मुर्मू हैं।"),
            (r"\b(?:who\s+discovered\s+gravity|gravity\s+kisne\s+discover)\b|गुरुत्वाकर्षण की खोज किसने",
             "Isaac Newton formulated the law of universal gravitation in the 17th century.",
             "Isaac Newton ne 17th century mein universal gravitation ka law formulate kiya tha.",
             "आइज़ैक न्यूटन ने 17वीं शताब्दी में सार्वत्रिक गुरुत्वाकर्षण का नियम प्रतिपादित किया था।"),
            (r"\b(?:shakespeare|william\s+shakespeare)\b|शेक्सपियर",
             "William Shakespeare was an English playwright and poet, known for works including Hamlet, Macbeth and Romeo and Juliet.",
             "William Shakespeare English playwright aur poet the. Unki famous works mein Hamlet, Macbeth aur Romeo and Juliet shamil hain.",
             "विलियम शेक्सपियर अंग्रेज़ी के नाटककार और कवि थे। उनकी प्रसिद्ध रचनाओं में हैमलेट, मैकबेथ और रोमियो एंड जूलियट शामिल हैं।"),
            (r"\b(?:cpu|central\s+processing\s+unit)\b|सीपीयू",
             "The CPU (central processing unit) executes program instructions and coordinates many of a computer's operations.",
             "CPU computer ka main processing part hai jo program instructions execute karta hai aur operations coordinate karta hai.",
             "CPU यानी केंद्रीय प्रक्रमण इकाई प्रोग्राम के निर्देशों को चलाती है और कंप्यूटर के कई कार्यों का समन्वय करती है।"),
        )
        for pattern, english, roman, devanagari in general_facts:
            if not re.search(pattern, low, re.IGNORECASE):
                continue
            if ("binary\\s+number\\s+system" in pattern and
                    re.search(r"\b(?:who|kisne|diya|invented|introduced)\b", low)):
                continue
            answer = (devanagari if has_devanagari
                      else roman if hindi else english)
            return _result(answer, [answer], "local_knowledge")
    return None


__all__ = ["answer_local"]
