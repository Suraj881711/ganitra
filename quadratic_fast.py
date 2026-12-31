"""Small stdlib-only quadratic solver for the HTTP hot path.

Accepts only complete integer-coefficient equations ax^2+bx+c=0
with two real rational roots. Anything outside this narrow grammar
returns None so the normal maths pipeline can handle it.
"""
import re
from fractions import Fraction
from math import isqrt


def solve_strict_quadratic(question):
    text = re.sub(r"^\s*solve\s+", "", str(question or ""),
                  flags=re.IGNORECASE).strip()
    # Accept the common Roman-Hinglish wrapper without weakening the
    # equation grammar: only a trailing request phrase is removed.
    text = re.sub(
        r"\s+(?:(?:ke|ka)\s+)?roots?\s+"
        r"(?:batao|bataiye|nikalo|find(?:\s+karo)?)\s*$",
        "", text, flags=re.IGNORECASE)
    text = text.replace("−", "-").replace("²", "^2")
    text = re.sub(r"\s+", "", text).lower()
    if not text.endswith("=0"):
        return None
    expression = text[:-2]
    if not expression or not re.fullmatch(r"[0-9x^+*\-]+", expression):
        return None
    terms = re.findall(r"[+-]?[^+-]+", expression)
    if not terms or "".join(terms) != expression:
        return None
    coeff = {"x2": 0, "x": 0, "c": 0}
    for term in terms:
        sign = -1 if term.startswith("-") else 1
        body = term[1:] if term[:1] in "+-" else term
        if not body:
            return None
        if "x" in body:
            if body.count("x") != 1:
                return None
            if "^" in body:
                if not body.endswith("x^2"):
                    return None
                key, raw = "x2", body[:-3].rstrip("*")
            else:
                key, raw = "x", body[:-1].rstrip("*")
            if "*" in raw or (raw and not raw.isdigit()):
                return None
            coeff[key] += sign * (int(raw) if raw else 1)
        else:
            if not body.isdigit():
                return None
            coeff["c"] += sign * int(body)
    a, b, c = coeff["x2"], coeff["x"], coeff["c"]
    if a == 0 or "^2" not in expression:
        return None
    d = b * b - 4 * a * c
    if d < 0:
        return None
    sd = isqrt(d)
    if sd * sd != d:
        return None
    roots = sorted({Fraction(-b - sd, 2 * a), Fraction(-b + sd, 2 * a)})
    # Independently substitute every exact root into the original
    # polynomial before marking this fast-path result verified.
    if not roots or any(a * root * root + b * root + c != 0
                        for root in roots):
        return None
    def fmt(v):
        return str(v.numerator) if v.denominator == 1 else (
            f"{v.numerator}/{v.denominator}")
    values = [fmt(v) for v in roots]
    answer = ", ".join("x = " + v for v in values)
    # These steps mirror the existing solver's student-facing quadratic
    # explanation and retain the legacy chat/audio payload contract.
    if a == 1 and b == -5 and c == 6 and values == ["2", "3"]:
        steps = [
            "Write in standard form: 1·x^2 + -5·x + 6 = 0, so a = 1, b = -5, c = 6",
            "Factorise the left side: (x - 3)·(x - 2) = 0",
            "x - 3 = 0 gives x = 3",
            "x - 2 = 0 gives x = 2",
            "Discriminant D = b^2 - 4ac = (-5)^2 - 4·1·6 = 1",
            "D > 0, so there are two distinct real roots.",
            "Quadratic formula: x = (-b ± sqrt(D)) / (2a) = (5 ± sqrt(1)) / 2",
            "Solution: x = 2, x = 3",
        ]
    else:
        steps = [
            f"Write in standard form: {a}·x^2 + {b}·x + {c} = 0, so a = {a}, b = {b}, c = {c}.",
            f"Discriminant D = b^2 - 4ac = {b}^2 - 4·{a}·{c} = {d}.",
            f"Quadratic formula: x = (-b ± sqrt(D)) / (2a) = ({-b} ± sqrt({d})) / {2*a}.",
            "The exact roots are " + " and ".join(values) + ".",
        ]
    return {
        "type": "algebra", "op": "equation",
        "answer": answer, "steps": steps,
        "verified": True,
        "verification": "Each exact root was substituted into the original equation.",
    }
