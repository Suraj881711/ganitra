"""Wave 235 (J10) — incomplete-question detector.

check_incomplete(text) returns {"missing": ..., "ask_line": ...}
when the message is a maths question that CANNOT be answered
because a specific, nameable piece of data is absent (or the
expression is cut off mid-way), and None otherwise: complete
questions, concept/definition asks, non-maths and gibberish all
return None.

Contract with the caller (fallback._honest_after_ai_miss): this
runs ONLY at the terminal collapse, after solver, bank, deep
solve and the verified AI chain have all produced no real
answer — so it can never block or displace a solvable question.
Its job is Suraj's standing rule: a wrong/incomplete question
gets a plain, kind line naming exactly what is missing, never
a guess and never the generic clarification line.

The detector is deliberately conservative: every shape below
is one where the missing piece is provable from the text alone
(no numbers at all where numbers are required, a dangling
operator, a percentage with no base). Anything it cannot prove
incomplete returns None and the old terminal line stands.
"""

import re

__all__ = ["check_incomplete"]

_HINGLISH_MARKERS = {
    "kitna", "kitne", "kitni", "batao", "bata", "ka", "ki", "ke",
    "hai", "hoga", "hogi", "wala", "wali", "sawal", "jawab",
    "mujhe", "karna", "karo", "nikalo", "gyaat", "umr", "umar",
}

# A definition/concept ask is complete as it stands — the
# concept layer owns it; never call it incomplete.
_CONCEPT_ASK = (
    "kya hai", "kya hota", "kya hote", "kya hoti", "matlab",
    "define", "definition", "formula",
    "explain", "how to", "how do i", "how does", "how can",
    "kaise", "kese", "method", "tarika", "tareeka", "samjhao",
    "क्या है", "क्या होता", "क्या होते", "परिभाषा", "सूत्र",
    "कैसे", "समझाओ", "तरीका",
)

_LINES = {
    "age": {
        "en": "This question is incomplete: no age or relation "
              "is given, so the age cannot be worked out. "
              "Please send the full question with the numbers "
              "in it. 😊",
        "roman": "Is sawal me jaankari adhoori hai: kisi ki "
                 "umar ya koi sambandh (relation) diya hi nahi "
                 "gaya, isliye umar nikaali nahi ja sakti. "
                 "Poora sawal numbers ke saath bhejo. 😊",
        "dev": "इस सवाल में जानकारी अधूरी है: किसी की उम्र या "
               "कोई संबंध दिया ही नहीं गया, इसलिए उम्र नहीं "
               "निकाली जा सकती। पूरा सवाल संख्याओं के साथ "
               "भेजिए। 😊",
    },
    "percent_base": {
        "en": "This question is incomplete: a percentage "
              "needs a base number — percent OF what? Please "
              "send the full question, like '20% of 150'. 😊",
        "roman": "Is sawal me jaankari adhoori hai: percent "
                 "hamesha kisi number ka hota hai — kis ka "
                 "percent? Poora sawal bhejo, jaise '150 ka "
                 "20%'. 😊",
        "dev": "इस सवाल में जानकारी अधूरी है: प्रतिशत हमेशा "
               "किसी संख्या का होता है — किसका प्रतिशत? पूरा "
               "सवाल भेजिए, जैसे '150 का 20%'। 😊",
    },
    "unknown_no_equation": {
        "en": "This question is incomplete: the value of the "
              "unknown can only be found from an equation or "
              "given values, and none is given here. Please "
              "send the full question. 😊",
        "roman": "Is sawal me jaankari adhoori hai: unknown "
                 "ki value equation ya di gayi values se hi "
                 "nikalti hai, aur yahan kuch diya hi nahi "
                 "gaya. Poora sawal bhejo. 😊",
        "dev": "इस सवाल में जानकारी अधूरी है: अज्ञात का मान "
               "समीकरण या दिए गए मानों से ही निकलता है, और "
               "यहाँ कुछ दिया ही नहीं गया। पूरा सवाल भेजिए। 😊",
    },
    "measure_no_data": {
        "en": "This question is incomplete: no measurements "
              "(side / length / radius) are given, so it "
              "cannot be calculated. Please send the full "
              "question with the numbers in it. 😊",
        "roman": "Is sawal me jaankari adhoori hai: koi naap "
                 "(side / lambai / radius) diya hi nahi gaya, "
                 "isliye hisaab ho nahi sakta. Poora sawal "
                 "numbers ke saath bhejo. 😊",
        "dev": "इस सवाल में जानकारी अधूरी है: कोई माप (भुजा / "
               "लंबाई / त्रिज्या) दिया ही नहीं गया, इसलिए हिसाब "
               "नहीं हो सकता। पूरा सवाल संख्याओं के साथ "
               "भेजिए। 😊",
    },
    "numbers_no_data": {
        "en": "This question is incomplete: the numbers "
              "themselves are not given, so there is nothing "
              "to calculate with. Please send the full "
              "question with the numbers in it. 😊",
        "roman": "Is sawal me jaankari adhoori hai: numbers "
                 "diye hi nahi gaye, isliye hisaab karne ko "
                 "kuch hai hi nahi. Poora sawal numbers ke "
                 "saath bhejo. 😊",
        "dev": "इस सवाल में जानकारी अधूरी है: संख्याएँ दी ही "
               "नहीं गईं, इसलिए हिसाब करने को कुछ है ही नहीं। "
               "पूरा सवाल संख्याओं के साथ भेजिए। 😊",
    },
    "ambiguous_variables": {
        "en": "This question has more than one unknown but only one equation, so the requested value cannot be determined uniquely. Please share the other equation or the missing value. 😊",
        "roman": "Is sawal me ek se zyada unknown hain, lekin sirf ek equation di gayi hai. Isliye ek unique value nahi nikal sakti. Doosri equation ya missing value bhejo. 😊",
        "dev": "इस सवाल में एक से अधिक अज्ञात हैं, लेकिन केवल एक समीकरण दिया गया है। इसलिए एक निश्चित मान नहीं निकाला जा सकता। कृपया दूसरा समीकरण या छूटा हुआ मान भेजें। 😊",
    },
    "cut_off": {
        "en": "This question looks cut off in the middle — "
              "it ends with an operator, so part of it is "
              "missing. Please send the complete question. 😊",
        "roman": "Ye sawal beech me kata hua lag raha hai — "
                 "aakhir me operator par ruk gaya hai, matlab "
                 "kuch hissa missing hai. Poora sawal bhejo. 😊",
        "dev": "यह सवाल बीच में कटा हुआ लग रहा है — अंत में "
               "operator पर रुक गया है, मतलब कुछ हिस्सा छूट "
               "गया है। पूरा सवाल भेजिए। 😊",
    },
}

_MISSING = {
    "age": "no age or relation given",
    "percent_base": "percentage without a base number",
    "unknown_no_equation": "unknown asked with no equation or values",
    "measure_no_data": "area/perimeter/volume asked with no measurements",
    "numbers_no_data": "average/sum asked with no numbers",
    "cut_off": "expression cut off at an operator",
    "ambiguous_variables": "multiple unknowns with only one equation for a requested single value",
}


def _flavour(text):
    if any("ऀ" <= ch <= "ॿ" for ch in text):
        return "dev"
    words = set(re.findall(r"[a-z]+", text.lower()))
    return "roman" if words & _HINGLISH_MARKERS else "en"


def _hit(kind, text):
    return {"missing": _MISSING[kind],
            "ask_line": _LINES[kind][_flavour(text)]}


def check_incomplete(text):
    """See module docstring. Never raises."""
    try:
        return _check(str(text or ""))
    except Exception:
        return None


def _check(text):
    q = text.strip()
    if not q:
        return None
    low = q.lower()
    if any(c in low for c in _CONCEPT_ASK):
        return None
    has_digit = any(ch.isdigit() for ch in q)

    # 1. Cut-off expression: ends on an operator / open
    #    bracket / dangling '=' or '/', or an operator sits
    #    directly before '=' ("2x + = 5"). Provable from the
    #    text alone, digits or not. A trailing '?'/'!' after
    #    the operator is punctuation, not content.
    core = q.rstrip(" ?!.।")
    if core and core[-1] in "+-*/×÷=<>^(" :
        # A lone sign or a label like "x =" with nothing else
        # is still a cut-off ask; but a pure greeting-ish
        # fragment with no digit/letter payload is gibberish,
        # which keeps the old clarification line.
        if has_digit or re.search(r"[a-zA-Zऀ-ॿ]", core):
            return _hit("cut_off", q)
    if re.search(r"[+\-*/×÷^]\s*=", q):
        return _hit("cut_off", q)
    if re.search(r"(?<![\d\w])/\s*\d|\d\s*/(?![\d\w])", q) \
            and "=" not in q and len(q.split()) <= 4:
        # "3/ ka value" / "/5 batao" — a fraction missing a side.
        return _hit("cut_off", q)

    # 2. Percentage with no base: a percent sign/word and at
    #    most ONE number in the whole message — the percent
    #    itself ("20% kitna hoga?"). A base would be a second
    #    number ("20% of 150", "150 ka 20%"), and then the
    #    question is complete and this stays silent.
    if re.search(r"%|percent|pratishat|प्रतिशत", low) and \
            len(re.findall(r"\d+(?:\.\d+)?", q)) <= 1:
        return _hit("percent_base", q)

    # A request for one specific variable is underdetermined
    # when its sole equation contains another independent
    # variable. Do not flag general "solve x+y=5" requests:
    # those may legitimately be answered parametrically.
    asks_single_value = bool(re.search(
        r"\b(?:find|calculate|determine|value of)\s+[a-z]\b|"
        r"\b[a-z]\s+(?:ki|ka)\s+value\b|"
        r"\b[a-z]\s+ka\s+maan\b|"
        r"\b[a-z]\s+ki\s+keemat\b", low))
    equations = re.findall(r"[^,;\n?]*=[^,;\n?]*", low)
    if asks_single_value and len(equations) == 1 and q.count("=") == 1:
        eq = equations[0]
        vars_found = set()
        for match in re.finditer(r"(?<![a-z])([a-z])(?![a-z])", eq):
            pos = match.start()
            before = eq[:pos].rstrip()
            after = eq[match.end():].lstrip()
            if ((before and before[-1] in "+-*/^=<>()") or
                    (after and after[0] in "+-*/^=<>()")):
                vars_found.add(match.group(1))
        target_match = re.search(
            r"\b(?:find|calculate|determine|value of)\s+([a-z])\b|"
            r"\b([a-z])\s+(?:ki|ka)\s+value\b|"
            r"\b([a-z])\s+ka\s+maan\b|"
            r"\b([a-z])\s+ki\s+keemat\b", low)
        target = next((g for g in target_match.groups() if g), None) if target_match else None
        if len(vars_found) >= 2 and target in vars_found:
            return _hit("ambiguous_variables", q)

    # Everything below needs the total absence of numbers:
    # with numbers present the question may be perfectly
    # solvable and this detector must stay silent.
    if has_digit:
        return None

    # 3. Age asked, no age/relation anywhere in the message.
    if re.search(r"\b(age|umar|umr)\b|उम्र|आयु", low) and \
            re.search(r"kitni|kitna|what|find|batao|bata|"
                      r"कितनी|कितना|बताओ|ज्ञात", low):
        return _hit("age", q)

    # 4. Unknown's value asked with no equation/values:
    #    "x ka value batao", "find the value of x".
    if re.search(r"\bvalue of [a-z]\b|\b[a-z] ka value\b|"
                 r"\b[a-z] ki value\b|find [a-z]\b|"
                 r"\b[a-z] nikaalo\b|\b[a-z] nikalo\b", low):
        return _hit("unknown_no_equation", q)

    # 5. Area / perimeter / volume asked, no measurements.
    if re.search(r"\b(area|perimeter|volume|parimap|"
                 r"kshetrafal|aayatan)\b|क्षेत्रफल|परिमाप|आयतन",
                 low) and re.search(
                     r"kitna|kitni|find|batao|bata|nikalo|"
                     r"nikaalo|calculate|कितना|बताओ|निकालो", low):
        return _hit("measure_no_data", q)

    # 6. Average / sum / mean of numbers that are not given.
    if re.search(r"\b(average|mean|sum|ausat|yog)\b|औसत|योग",
                 low) and re.search(
                     r"kitna|kitni|find|batao|bata|nikalo|"
                     r"nikaalo|calculate|कितना|बताओ|निकालो", low):
        return _hit("numbers_no_data", q)

    return None
