"""Word problems: percentage change, distance = speed × time,
two numbers from sum & product, and simple interest."""
import re
from fractions import Fraction
from math import isqrt

from sympy import Eq, Matrix, Rational, solve, symbols

from .expression_parser import fmt_num


def solve_word_problem(question: str):
    q = question.lower()

    # Three-plan investment: exact Cramer's Rule system.
    if ("cramer" in q or re.search(r"\b(?:three|3) plans?\b", q)) and \
            "annual income" in q:
        m_total = re.search(r"invests?\s+(?:rs\.?\s*)?([\d,]+)", q)
        m_income = re.search(
            r"total annual income.*?(?:rs\.?\s*)?([\d,]+)", q)
        m_diff = re.search(
            r"first (?:two|2) investments?.*?"
            r"(?:rs\.?\s*)?([\d,]+)\s+more than", q)
        rates = re.findall(r"(\d+(?:\.\d+)?)\s*%", q)
        if m_total and m_income and m_diff and len(rates) >= 3:
            total = int(m_total.group(1).replace(",", ""))
            income = int(m_income.group(1).replace(",", ""))
            difference = int(m_diff.group(1).replace(",", ""))
            r1, r2, r3 = [Rational(v) for v in rates[:3]]
            A = Matrix([[1, 1, 1], [r1, r2, r3],
                        [r1, r2, -r3]])
            b = Matrix([total, income * 100, difference * 100])
            D = A.det()
            if D != 0:
                determinants = []
                for col in range(3):
                    M = A.copy()
                    M[:, col] = b
                    determinants.append(M.det())
                values = [v / D for v in determinants]
                if all(v.is_integer is True and v >= 0 for v in values):
                    amounts = [int(v) for v in values]
                    answer = ", ".join(fmt_num(v) for v in amounts[:2])
                    answer += " and " + fmt_num(amounts[2])
                    steps = [
                        f"x + y + z = {total}",
                        f"{fmt_num(r1)}x + {fmt_num(r2)}y + "
                        f"{fmt_num(r3)}z = {income * 100}",
                        f"{fmt_num(r1)}x + {fmt_num(r2)}y - "
                        f"{fmt_num(r3)}z = {difference * 100}",
                        f"Determinant D = {D}; D₁ = {determinants[0]}, "
                        f"D₂ = {determinants[1]}, D₃ = {determinants[2]}.",
                        "By Cramer's Rule: x = D₁/D, y = D₂/D, z = D₃/D.",
                        f"Amounts invested = {answer}.",
                    ]
                    return {"type": "word_problem", "op": "three_plan_cramer",
                            "answer": answer, "value": amounts,
                            "steps": steps}

    # Symbolic total-cost expression from two unit prices.
    m_cost = re.search(
        r"(?:one|1)\s+plate\s+of\s+.+?\s+costs?\s*"
        r"(?:₹|rs\.?\s*)?(\d+(?:\.\d+)?)\s+and\s+"
        r"(?:one|1)\s+plate\s+of\s+.+?\s+costs?\s*"
        r"(?:₹|rs\.?\s*)?(\d+(?:\.\d+)?)", q)
    if m_cost and re.search(r"\bx\s+plates?\b", q) and \
            re.search(r"\by\s+plates?\b", q) and "total amount" in q:
        c1, c2 = map(fmt_num, m_cost.groups())
        return {"type": "word_problem", "op": "cost_expression",
                "answer": f"{c1}x + {c2}y",
                "steps": [
                    f"Cost of x plates = {c1}x.",
                    f"Cost of y plates = {c2}y.",
                    f"Total amount = {c1}x + {c2}y.",
                ]}

    # Two unknowns from their sum and positive difference.
    m = re.search(
        r"sum of (?:the )?(?:(?:two|2) )?numbers? is (\d+).*?"
        r"(?:their )?difference is (\d+)", q)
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
        r"sum of (?:the )?digits of (?:a )?(?:two|2)[- ]digit number"
        r" is (\d+).*?revers(?:ed|ing).*?(\d+)\s+more "
        r"than (?:the )?original", q)
    if m:
        digit_sum, delta = map(int, m.groups())
        if delta % 9 == 0:
            gap = delta // 9
            tens = (digit_sum - gap) // 2
            units = (digit_sum + gap) // 2
            if (digit_sum - gap) % 2 == 0 and 0 <= tens <= 9 \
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
        r"product of (?:(?:two|2) )?consecutive integers? is (\d+)", q)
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
    m = re.search(r"mean of (\d+) numbers? is (\d+)", q)
    if m:
        count, mean = map(int, m.groups())
        listed = re.search(r"(?:the )?numbers? are\s+([^.!?]+)", q)
        if listed:
            known = [int(v) for v in re.findall(r"\d+", listed.group(1))]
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
        r"sides of (?:one|1|the first) triangle are\s+"
        r"(\d+(?:\.\d+)?)\s*cm[, ]+"
        r"(\d+(?:\.\d+)?)\s*cm[, ]+(?:and\s+)?"
        r"(\d+(?:\.\d+)?)\s*cm", q)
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
        r"(?:two|2) trains? of lengths? (\d+(?:\.\d+)?)\s*m "
        r"and (\d+(?:\.\d+)?)\s*m.*?"
        r"run at (\d+(?:\.\d+)?)\s*km/h "
        r"and (\d+(?:\.\d+)?)\s*km/h.*?"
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
        r"(?:two|2) articles at (?:rs\.?\s*)?(\d+(?:\.\d+)?)"
        r" each.*?one.*?(?:gain|gains) (\d+(?:\.\d+)?)%"
        r".*?other.*?(?:loss|loses) (\d+(?:\.\d+)?)%", q)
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
