"""Function composition schemas used by the topic directory and chat solver."""
import re

import sympy as sp

from .expression_parser import fmt, parse_expression


def solve_function_composition(question):
    """Solve explicit f(x), g(x) definitions followed by gof(x).

    By convention gof means g composed with f: g(f(x)). This
    strict schema declines unless both definitions and the
    requested composition are present, so ordinary equations
    and function-evaluation questions keep their existing route.
    """
    q = str(question or "")
    if not re.search(r"\bg\s*o\s*f\s*\(\s*x\s*\)", q, re.I):
        return None
    fm = re.search(
        r"\bf\s*\(\s*x\s*\)\s*=\s*(.+?)\s+and\s+g\s*\(",
        q, re.I)
    gm = re.search(
        r"\bg\s*\(\s*x\s*\)\s*=\s*(.+?)"
        r"\s*,?\s*(?:find|evaluate|calculate|compute|what\s+is)\b",
        q, re.I)
    if not fm or not gm:
        return None
    try:
        f_expr = parse_expression(fm.group(1).strip())
        g_expr = parse_expression(gm.group(1).strip())
        x = sp.Symbol("x")
        if f_expr.free_symbols - {x} or g_expr.free_symbols - {x}:
            return None
        composed = sp.simplify(g_expr.subs(x, f_expr, simultaneous=True))
    except Exception:
        return None
    if composed.free_symbols - {x}:
        return None
    f_text, g_text, answer = fmt(f_expr), fmt(g_expr), fmt(composed)
    return {
        "type": "functions",
        "op": "composition",
        "answer": answer,
        "value": composed,
        "steps": [
            f"f(x) = {f_text}",
            f"g(x) = {g_text}",
            f"gof(x) means g(f(x)), so substitute f(x) into g.",
            f"gof(x) = {answer}",
        ],
    }
