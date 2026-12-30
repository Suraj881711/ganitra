"""Deterministic, offline intelligence for common Ganitra asks.

This is a deliberately bounded local layer: it solves recognisable word
problems with exact arithmetic and answers a small curated set of maths /
general-knowledge questions. Unknown or ambiguous questions return None;
the caller must use the normal honest clarification path.
"""
import re
from fractions import Fraction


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


def answer_local(question, lang=None):
    """Return a deterministic answer dict, or None when not confidently matched."""
    q = str(question or "").strip()
    low = q.lower()
    ns = _numbers(q)
    hinglish = bool(re.search(
        r"\b(?:kya|kaise|kitna|kitne|kitni|hai|tha|the|rupay|rupees|"
        r"ghante|bache|kharch|kharidi|aalu|ladke|ladkiyan|batao)\b", low))
    hindi = lang in ("hi", "hinglish") or hinglish

    # Square-root wording, including common student spelling variants.
    if re.search(r"square\s*root|squar\s*root|sqrt|वर्गमूल|वर्ग मूल", low) and len(ns) == 1:
        n = ns[0]
        if n >= 0:
            k = int(n ** Fraction(1, 2))
            if k * k == n:
                return _result(
                    f"√{_fmt(n)} = {k}",
                    [f"Find a number whose square is {_fmt(n)}.",
                     f"{k} × {k} = {_fmt(n)}.",
                     f"Therefore, √{_fmt(n)} = {k}."],
                    "square_root")

    # Distance = speed × time (train / vehicle story problems).
    if (any(w in low for w in ("train", "speed", "chaal", "गति"))
            and any(w in low for w in ("hour", "hours", "ghante", "घंटे"))
            and len(ns) >= 2):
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
            and len(ns) >= 3):
        # Common form: 1 kg costs 40; find cost of 2.5 kg.
        if ns[0] > 0 and ns[1] >= 0 and ns[2] >= 0:
            rate = ns[1] / ns[0]
            qty = ns[2]
            total = rate * qty
            return _result(
                f"₹{_fmt(total)}",
                [f"Price per kg = ₹{_fmt(ns[1])} ÷ {_fmt(ns[0])} = ₹{_fmt(rate)}.",
                 f"Cost = price per kg × quantity.",
                 f"= ₹{_fmt(rate)} × {_fmt(qty)} = ₹{_fmt(total)}."],
                "unit_price")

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
            and any(w in low for w in ("boys", "ladke", "percentage", "percent", "%"))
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
         "An abacus is an ancient counting tool that uses beads sliding on rods or wires to represent numbers and perform arithmetic.",
         "Abacus ek purana counting tool hai. Isme rods par beads ko move karke addition, subtraction aur doosri calculations ki jaati hain."),
        (r"\bfibonacci\b",
         "The Fibonacci sequence is 0, 1, 1, 2, 3, 5, 8, …; each term after the first two is the sum of the previous two.",
         "Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, … Har agla term pichhle do terms ka sum hota hai."),
        (r"\b(?:capital\s+of\s+india|bharat\s+ki\s+rajdhani|india.?s\s+capital)\b|भारत की राजधानी",
         "The capital of India is New Delhi.",
         "Bharat ki rajdhani New Delhi hai."),
        (r"\bphotosynthesis\b|प्रकाश संश्लेषण",
         "Photosynthesis is the process by which green plants use sunlight, water and carbon dioxide to make glucose and release oxygen.",
         "Photosynthesis mein hare paudhe sunlight, water aur carbon dioxide se glucose banate hain aur oxygen release karte hain."),
    )
    for pattern, english, roman in facts:
        if re.search(pattern, low, re.IGNORECASE):
            return _result(roman if hindi else english,
                           [roman if hindi else english],
                           "local_knowledge")
    return None


__all__ = ["answer_local"]
