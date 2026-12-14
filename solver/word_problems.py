"""Word problems: percentage change, distance = speed × time,
two numbers from sum & product, and simple interest."""
import re
from fractions import Fraction
from math import isqrt

from sympy import Eq, solve, symbols

from .expression_parser import fmt_num


def solve_word_problem(question: str):
    q = question.lower()

    # Two unknowns from their sum and positive difference.
    m = re.search(
        r"sum of (?:the )?(?:two )?numbers? is (\\d+).*?"
        r"(?:their )?difference is (\\d+)", q)
    if m:
        total, diff = map(int, m.groups())
        if total >= diff >= 0 and (total + diff) % 2 == 0:
            larger = (total + diff) // 2
            smaller = (total - diff) // 2
            return {"type": "word_problem", "op": "sum_difference",
                    "answer": f"{larger} and {smaller}",
                    "value": [larger, smaller],
                    "steps": [
                        f"Larger number = (sum + difference) / 2 = "
                        f"({total} + {diff}) / 2 = {larger}",
                        f"Smaller number = (sum - difference) / 2 = "
                        f"({total} - {diff}) / 2 = {smaller}",
                    ]}

    # A two-digit number reconstructed from its digit sum and
    # the amount by which its reversal is larger.
    m = re.search(
        r"sum of (?:the )?digits of (?:a )?two[- ]digit number"
        r" is (\\d+).*?revers(?:ed|ing).*?(\\d+)\\s+more "
        r"than (?:the )?original", q)
    if m:
        digit_sum, delta = map(int, m.groups())
        if delta % 9 == 0:
            gap = delta // 9
            tens = (digit_sum - gap) // 2
            units = (digit_sum + gap) // 2
            if (digit_sum - gap) % 2 == 0 and 0 <= tens <= 9 \\
                    and 0 <= units <= 9 and tens != 0:
                number = 10 * tens + units
                return {"type": "word_problem", "op": "reversed_digits",
                        "answer": str(number), "value": number,
                        "steps": [
                            f"Let the tens digit be a and the units digit b.",
                            f"a + b = {digit_sum}; 9(b - a) = {delta}.",
                            f"a = {tens}, b = {units}, so the number is "
                            f"{number}.",
                        ]}

    # Product of two consecutive integers: n(n+1) = P.
    m = re.search(
        r"product of (?:two )?consecutive integers? is (\\d+)", q)
    if m:
        product = int(m.group(1))
        disc = 1 + 4 * product
        root = isqrt(disc)
        if root * root == disc and (root - 1) % 2 == 0:
            first = (root - 1) // 2
            second = first + 1
            return {"type": "word_problem", "op": "consecutive_integers",
                    "answer": f"{first} and {second}",
                    "value": [first, second],
                    "steps": [
                        f"Let the integers be n and n + 1.",
                        f"n(n + 1) = {product}, so n² + n - "
                        f"{product} = 0.",
                        f"n = {first}; the integers are {first} and "
                        f"{second}.",
                    ]}

    # Missing value from a mean when all other values are listed.
    m = re.search(r"mean of (\\d+) numbers? is (\\d+)", q)
    if m:
        count, mean = map(int, m.groups())
        listed = re.search(r"(?:the )?numbers? are\\s+([^.!?]+)", q)
        if listed:
            known = [int(v) for v in re.findall(r"\\d+", listed.group(1))]
            if len(known) == count - 1:
                missing = count * mean - sum(known)
                return {"type": "word_problem", "op": "missing_mean_value",
                        "answer": str(missing), "value": missing,
                        "steps": [
                            f"Total of all {count} numbers = "
                            f"{count} × {mean} = {count * mean}.",
                            f"Sum of the listed numbers = "
                            f"{sum(known)}.",
                            f"Missing number = {count * mean} - "
                            f"{sum(known)} = {missing}.",
                        ]}

    # Congruent triangles have equal corresponding sides, so their
    # perimeters are equal too.
    m = re.search(
        r"sides of (?:one|the first) triangle are\\s+"
        r"(\\d+(?:\\.\\d+)?)\\s*cm[, ]+"
        r"(\\d+(?:\\.\\d+)?)\\s*cm[, ]+(?:and\\s+)?"
        r"(\\d+(?:\\.\\d+)?)\\s*cm", q)
    if m and "congruent" in q and "perimeter" in q:
        sides = [float(v) for v in m.groups()]
        perimeter = sum(sides)
        return {"type": "word_problem", "op": "congruent_triangle_perimeter",
                "answer": fmt_num(perimeter) + " cm",
                "value": perimeter,
                "steps": [
                    "Congruent triangles have equal corresponding sides.",
                    "Their perimeters are therefore equal.",
                    "Perimeter = " + " + ".join(fmt_num(v) for v in sides)
                    + f" = {fmt_num(perimeter)} cm.",
                ]}

    # Two trains cross: add speeds in opposite directions, subtract
    # speeds in the same direction. Convert km/h to m/s exactly.
    m = re.search(
        r"trains? of lengths? (\\d+(?:\\.\\d+)?)\\s*m "
        r"and (\\d+(?:\\.\\d+)?)\\s*m.*?"
        r"run at (\\d+(?:\\.\\d+)?)\\s*km/h "
        r"and (\\d+(?:\\.\\d+)?)\\s*km/h.*?"
        r"(opposite|same) direction", q)
    if m and re.search(r"(?:how much time|in how much time|time.*cross)",
                       q):
        l1, l2, v1, v2 = map(Fraction, m.groups()[:4])
        direction = m.group(5)
        relative = v1 + v2 if direction == "opposite" else abs(v1 - v2)
        if relative:
            seconds = (l1 + l2) * 18 / (5 * relative)
            return {"type": "word_problem", "op": "train_crossing_time",
                    "answer": fmt_num(float(seconds)) + " seconds",
                    "value": float(seconds),
                    "steps": [
                        f"Total distance to cross = {fmt_num(float(l1+l2))} m.",
                        ("Relative speed = sum of speeds" if
                         direction == "opposite" else
                         "Relative speed = difference of speeds")
                        + f" = {fmt_num(float(relative))} km/h.",
                        f"Time = distance ÷ relative speed = "
                        f"{fmt_num(float(seconds))} seconds.",
                    ]}

    # Two articles sold at the same price, one at a gain and one at
    # an equal-rate loss: calculate on total cost, not on selling price.
    m = re.search(
        r"two articles at (?:rs\\.?\\s*)?(\\d+(?:\\.\\d+)?)"
        r" each.*?one.*?(?:gain|gains) (\\d+(?:\\.\\d+)?)%"
        r".*?other.*?(?:loss|loses) (\\d+(?:\\.\\d+)?)%", q)
    if m and re.search(r"overall (?:profit|loss)|overall", q):
        sp, gain, loss = map(Fraction, m.groups())
        cp1 = sp / (1 + gain / 100)
        cp2 = sp / (1 - loss / 100)
        total_cp, total_sp = cp1 + cp2, 2 * sp
        pct = abs((total_cp - total_sp) / total_cp * 100)
        kind = "loss" if total_cp > total_sp else "profit"
        return {"type": "word_problem", "op": "same_sp_gain_loss",
                "answer": f"{kind.title()} of {fmt_num(float(pct))}%",
                "value": float(pct),
                "steps": [
                    f"Cost price of first article = {fmt_num(float(sp))} "
                    f"÷ (1 + {fmt_num(float(gain))}/100).",
                    f"Cost price of second article = {fmt_num(float(sp))} "
                    f"÷ (1 - {fmt_num(float(loss))}/100).",
                    f"Total cost price = {fmt_num(float(total_cp))}; "
                    f"total selling price = {fmt_num(float(total_sp))}.",
                    f"Overall {kind} percentage = "
                    f"{fmt_num(float(pct))}%.",
                ]}

    # Simple interest: "simple interest on 1000 at 5% for 2 years"
    m = re.search(
        r"simple\s+interest\s+on\s+(\d+(?:\.\d+)?)\s+at\s+"
        r"(\d+(?:\.\d+)?)\s*%\s*(?:per\s+annum\s+)?for\s+"
        r"(\d+(?:\.\d+)?)\s*years?",
        q,
    )
    if m:
        P, R, T = (float(m.group(i)) for i in (1, 2, 3))
        si = P * R * T / 100.0
        steps = [
            "Simple Interest = P × R × T / 100",
            f"= {fmt_num(P)} × {fmt_num(R)} × {fmt_num(T)} / 100 "
            f"= {fmt_num(si)}",
            f"Total amount = P + SI = {fmt_num(P + si)}",
        ]
        return {"type": "word_problem", "op": "simple_interest",
                "answer": fmt_num(si), "value": si, "steps": steps}

    # Percent increase/decrease: "increase by 15% of 240"
    m = re.search(
        r"(increase|decrease)\s+by\s+(\d+(?:\.\d+)?)%\s+of\s+"
        r"(\d+(?:\.\d+)?)", q)
    if m:
        op, pct, base = m.groups()
        pct_f, base_f = float(pct), float(base)
        change = base_f * pct_f / 100.0
        value = base_f + change if op == "increase" else base_f - change
        steps = [
            f"{pct}% of {fmt_num(base_f)} = {fmt_num(base_f)} × "
            f"{fmt_num(pct_f)}/100 = {fmt_num(change)}",
            f"{'Add to' if op == 'increase' else 'Subtract from'} the "
            f"original: {fmt_num(base_f)} "
            f"{'+' if op == 'increase' else '-'} {fmt_num(change)} "
            f"= {fmt_num(value)}",
        ]
        return {"type": "word_problem", "op": "percent_change",
                "answer": fmt_num(value), "value": value, "steps": steps}

    # Distance = speed × time: "60 km/h for 2 hours"
    m = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:km/h|mph|m/s)\s*for\s+(\d+(?:\.\d+)?)\s*"
        r"(?:hours?|hrs?|h|seconds?|sec|s)\b", q)
    if m:
        v, t = float(m.group(1)), float(m.group(2))
        steps = [
            "Distance = speed × time",
            f"= {fmt_num(v)} × {fmt_num(t)} = {fmt_num(v * t)}",
        ]
        return {"type": "word_problem", "op": "distance",
                "answer": fmt_num(v * t), "value": v * t, "distance": v * t,
                "steps": steps}

    # Two numbers: "sum is 10 and product is 21"
    m = re.search(
        r"sum\s+is\s+(\d+(?:\.\d+)?)\s+and\s+product\s+is\s+"
        r"(\d+(?:\.\d+)?)", q)
    if m:
        S, P = float(m.group(1)), float(m.group(2))
        xv, yv = symbols("x y")
        sol = solve((Eq(xv + yv, S), Eq(xv * yv, P)), (xv, yv))
        pairs = [tuple(fmt_num(float(v)) for v in s) for s in sol]
        steps = [
            f"Let the numbers be x and y: x + y = {fmt_num(S)} and "
            f"x·y = {fmt_num(P)}",
            "Substitute y = S - x into the product equation and solve "
            "the quadratic.",
            "Pairs (x, y): " + ", ".join(f"({a}, {b})" for a, b in pairs),
        ]
        return {"type": "word_problem", "op": "sum_product",
                "answer": ", ".join(f"({a}, {b})" for a, b in pairs),
                "solutions": [list(p) for p in pairs], "steps": steps}

    return {"type": "word_problem", "op": "unknown",
            "answer": "No word-problem pattern matched. Try a form like "
                      "'increase by 15% of 240', '60 km/h for 2 hours' "
                      "or 'sum is 10 and product is 21'.",
            "steps": []}
