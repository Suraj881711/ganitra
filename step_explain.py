"""step_explain.py -- Human Brain phase 2: step-level explanations.

build_step_explanation(question, steps, step_no, lang="en") explains, in
simple words, what changed between working lines step_no - 1 and step_no.
English by default; Roman Hinglish when lang="hi". Standard library only.

Wave 235 vendoring note (28 Nov 2026): this module is the Blackbox AI
deliverable staged at ~/workspace/ganitra-incoming/step_explain.py
(7/7 staging tests there), vendored into the app tree WITHOUT its
embedded unittest block -- those cases are re-pinned in
test/test_wave235_integrations.py. The detection code below is the
deliverable byte-for-byte; the integration in doubt.py accepts ONLY
the "square_expanded" operation, for a measured reason: on this
app's real step shapes the other detectors misfire -- the house
steps write the unknown as "2\u00b7x" (which _coef_x cannot read, so
divided/multiplied return "rewritten" on every probed algebra
step), and fractions_combined fires on the arithmetic solver's
SIBLING evaluation lines ("1 \u00f7 2 = 1/2" -> "1 \u00f7 3 = 1/3" are
parallel sub-computations, not a transformation; its
_eval_side(prev) == _eval_side(curr) test is also true when both
sides are unparseable, None == None). square_expanded is anchored
in the step text itself (a "(...)^2" in the previous line and a
"^2" in the current one) and was correct on every probed case.
Future waves: do not widen doubt.py's acceptance without
re-probing against real solver steps first.
"""

import ast
import re
from fractions import Fraction

__all__ = ["build_step_explanation"]


def _split_equation(line):
    if "=" not in line:
        return None
    lhs, rhs = line.split("=", 1)
    lhs, rhs = lhs.strip(), rhs.strip()
    if not lhs or not rhs:
        return None
    return lhs, rhs


def _terms(side):
    compact = side.replace(" ", "")
    if not compact:
        return []
    if compact[0] not in "+-":
        compact = "+" + compact
    return re.findall(r"[+-][^+-]+", compact)


def _flip(term):
    return ("-" if term[0] == "+" else "+") + term[1:]


def _fmt(value):
    if isinstance(value, Fraction):
        if value.denominator == 1:
            return str(value.numerator)
        return f"{value.numerator}/{value.denominator}"
    return str(value)


def _number(text):
    try:
        return Fraction(text.strip())
    except (ValueError, ZeroDivisionError):
        return None


def _eval_side(side):
    """Evaluate a number-only side ('11 - 3', '3/6 + 2/6') to a Fraction.

    Returns None when the side contains letters or anything else.
    """
    try:
        tree = ast.parse(side, mode="eval")
    except SyntaxError:
        return None

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return Fraction(str(node.value))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            value = walk(node.operand)
            if value is None:
                return None
            return -value if isinstance(node.op, ast.USub) else value
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            left, right = walk(node.left), walk(node.right)
            if left is None or right is None:
                return None
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if right == 0:
                return None
            return left / right
        return None

    return walk(tree)


def _coef_x(side):
    compact = side.replace(" ", "")
    if compact in ("x", "+x"):
        return Fraction(1)
    if compact == "-x":
        return Fraction(-1)
    match = re.fullmatch(r"([+-]?\d+(?:\.\d+)?)x", compact)
    if match:
        return _number(match.group(1))
    return None


def _detect_operation(prev, curr):
    """Return (operation_key, detail_dict) describing prev -> curr."""
    prev_eq = _split_equation(prev)
    curr_eq = _split_equation(curr)
    if prev_eq and curr_eq:
        p_lhs, p_rhs = prev_eq
        c_lhs, c_rhs = curr_eq
        # 1. A term moved across '=' with its sign flipped.
        for prev_side, curr_old, curr_new in ((p_lhs, c_lhs, c_rhs), (p_rhs, c_rhs, c_lhs)):
            for term in _terms(prev_side):
                if _flip(term) in _terms(curr_new) and term not in _terms(curr_old):
                    return "moved_term", {
                        "term": term, "flipped": _flip(term),
                        "from_side": "left" if prev_side == p_lhs else "right",
                    }
        # 2. Both sides divided or multiplied by the same number.
        p_coef, c_coef = _coef_x(p_lhs), _coef_x(c_lhs)
        if p_coef is not None and c_coef is not None and p_coef != c_coef and c_coef != 0:
            factor = p_coef / c_coef
            p_val, c_val = _eval_side(p_rhs), _eval_side(c_rhs)
            if p_val is not None and c_val is not None and p_val / factor == c_val:
                if abs(factor) > 1:
                    return "divided", {"n": _fmt(factor), "prev_rhs": p_rhs,
                                       "curr_rhs": c_rhs, "prev_lhs": p_lhs, "curr_lhs": c_lhs}
                if abs(factor) < 1:
                    return "multiplied", {"n": _fmt(1 / factor), "prev_rhs": p_rhs,
                                          "curr_rhs": c_rhs, "prev_lhs": p_lhs, "curr_lhs": c_lhs}
        # 3. x / n became x (both sides multiplied by n).
        match = re.fullmatch(r"([+-]?)x/(\d+(?:\.\d+)?)", p_lhs.replace(" ", ""))
        if match and _coef_x(c_lhs) == 1:
            times = _number(match.group(2))
            p_val, c_val = _eval_side(p_rhs), _eval_side(c_rhs)
            if times is not None and p_val is not None and c_val is not None and p_val * times == c_val:
                return "multiplied", {"n": _fmt(times), "prev_rhs": p_rhs,
                                      "curr_rhs": c_rhs, "prev_lhs": p_lhs, "curr_lhs": c_lhs}
        # 4. One side was simplified (same value, tidier text).
        for side_p, side_c in ((p_lhs, c_lhs), (p_rhs, c_rhs)):
            value_p, value_c = _eval_side(side_p), _eval_side(side_c)
            if value_p is not None and value_p == value_c and side_p != side_c:
                return "simplified", {"side_text": side_p, "value": _fmt(value_p)}
    # 5. A square was expanded, e.g. (x + 3)^2 -> x^2 + 6x + 9.
    if re.search(r"\([^()]*\)\s*\^\s*2", prev) and "^2" in curr:
        match = re.search(r"\(\s*([^()]+?)\s*\)\s*\^\s*2", prev)
        return "square_expanded", {"base": match.group(1).strip() if match else ""}
    # 6. Fractions were combined (common denominator, or added into one).
    if "/" in prev and "/" in curr:
        if curr.count("/") < prev.count("/"):
            return "fractions_combined", {"kind": "added"}
        if _eval_side(prev) == _eval_side(curr) and prev != curr:
            return "fractions_combined", {"kind": "common_denominator"}
    if _eval_side(prev) is not None and _eval_side(prev) == _eval_side(curr) and prev != curr:
        return "simplified", {"side_text": prev, "value": _fmt(_eval_side(prev))}
    return "rewritten", {}


def _explain(operation, detail, prev, curr, lang):
    hi = lang == "hi"
    if operation == "moved_term":
        term, flipped = detail["term"], detail["flipped"]
        side = "left" if detail["from_side"] == "left" else "right"
        other = "right" if side == "left" else "left"
        if hi:
            return [
                f"Pehle {term} '=' ke {side} side par tha.",
                f"Jab koi term '=' ke us paar jaata hai, toh uska sign badal jaata hai — {term} udhar gaya toh {flipped} ho gaya.",
                "Baaki sab same hai; equation ab bhi balanced hai.",
            ]
        return [
            f"The term {term} was on the {side} of '=' in the previous step.",
            f"When a term moves across '=', its sign changes — {term} becomes {flipped} on the {other} side.",
            "Nothing else changed, so the equation is still balanced.",
        ]
    if operation in ("divided", "multiplied"):
        n = detail["n"]
        symbol = "÷" if operation == "divided" else "×"
        if hi:
            verb = "divide" if operation == "divided" else "multiply"
            return [
                f"Dono sides ko {n} se {verb} kiya gaya.",
                "'=' ke ek side par jo karte hain, wahi dusri side par bhi karna padta hai — tabhi equation balanced rehti hai.",
                f"Isliye {detail['prev_rhs']} {symbol} {n} = {detail['curr_rhs']}, aur {detail['prev_lhs']} {symbol} {n} se {detail['curr_lhs']} ban gaya.",
            ]
        verb = "divided" if operation == "divided" else "multiplied"
        return [
            f"Both sides were {verb} by {n}.",
            "Whatever we do to one side of '=', we must do to the other side too — that keeps the equation balanced.",
            f"So {detail['prev_rhs']} {symbol} {n} = {detail['curr_rhs']}, and {detail['prev_lhs']} {symbol} {n} is {detail['curr_lhs']}.",
        ]
    if operation == "square_expanded":
        base = detail["base"]
        if hi:
            return [
                f"Square ({base})^2 ko khol diya gaya (expand kiya gaya).",
                "Formula yaad rakho: (a + b)² = a² + 2ab + b² — dono terms ka square, phir unka product × 2.",
                f"Isi se {prev} se {curr} bana.",
            ]
        return [
            f"The square ({base})^2 was opened up (expanded).",
            "We use (a + b)² = a² + 2ab + b²: square each term, then add twice their product.",
            f"That is how {prev} became {curr}.",
        ]
    if operation == "fractions_combined":
        if detail["kind"] == "added":
            if hi:
                return [
                    "Dono fractions ko jod kar ek hi fraction bana diya gaya.",
                    "Pehle dono ka denominator same kiya, phir numerators ko jod diya.",
                    f"Isse {curr} mila.",
                ]
            return [
                "The fractions were added together into a single fraction.",
                "First both fractions were given the same denominator, then their numerators were added.",
                f"That gives {curr}.",
            ]
        if hi:
            return [
                "Dono fractions ka denominator same banaya gaya.",
                "Fraction ki value nahi badalti jab uske upar aur neeche same number se multiply karte hain.",
                f"Isliye {prev} se {curr} bana.",
            ]
        return [
            "Both fractions were given the same denominator.",
            "A fraction keeps its value when its top and bottom are multiplied by the same number.",
            f"So {prev} became {curr}.",
        ]
    if operation == "simplified":
        if hi:
            return [
                f"Ek side ka hisaab poora kar liya: {detail['side_text']} = {detail['value']}.",
                "Side ko simplify karne se equation nahi badalti — sirf saaf dikhne lagti hai.",
            ]
        return [
            f"The arithmetic on one side was worked out: {detail['side_text']} = {detail['value']}.",
            "Simplifying a side does not change the equation — it only makes it tidier.",
        ]
    if hi:
        return [
            "Is line ko dobara simple tareeke se likha gaya.",
            f"Pichli line se milao: {prev} se {curr} bana.",
        ]
    return [
        "This line was rewritten in a simpler form.",
        f"Compare it with the previous line: {prev} became {curr}.",
    ]


def build_step_explanation(question, steps, step_no, lang="en"):
    """Explain what changed between steps[step_no - 2] and steps[step_no - 1].

    step_no is 1-based: step 2 explains the change from step 1 to step 2.
    Returns a dict with the question, the two lines, the detected
    operation, a 2-4 line explanation and the full working with the
    explained step marked — or None when steps / step_no are unusable.
    """
    if not isinstance(steps, list) or not steps:
        return None
    if isinstance(step_no, bool) or not isinstance(step_no, int):
        return None
    if step_no < 2 or step_no > len(steps):
        return None
    prev, curr = steps[step_no - 2], steps[step_no - 1]
    if not isinstance(prev, str) or not isinstance(curr, str):
        return None
    prev, curr = prev.strip(), curr.strip()
    if not prev or not curr or prev == curr:
        return None
    operation, detail = _detect_operation(prev, curr)
    language = "hi" if lang == "hi" else "en"
    marker = "  <-- yeh step" if language == "hi" else "  <-- this step"
    working = []
    for i, line in enumerate(steps, start=1):
        text = line.strip() if isinstance(line, str) else str(line)
        working.append(f"{i}. {text}{marker if i == step_no else ''}")
    return {
        "question": question if isinstance(question, str) else "",
        "step_no": step_no,
        "previous": prev,
        "current": curr,
        "operation": operation,
        "explanation": _explain(operation, detail, prev, curr, language),
        "working": working,
    }
