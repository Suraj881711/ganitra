"""Complex numbers: arithmetic, conjugate, modulus, argument."""
import re

import sympy as sp

from .expression_parser import fmt, fmt_num, parse_expression


def _fmt_complex(value):
    """Render SymPy's imaginary unit as the school-standard lowercase i."""
    return fmt(value).replace("I", "i")


def _extract_expr(q: str) -> str:
    """Pull the complex expression out of the question text."""
    t = q.strip()
    # Wave 38: "the" and the trailing full stop survived this
    # cleanup and broke the parse ("the 3 + 4*I."), so EVERY
    # standard ask — modulus of 3 + 4i, (2 + 3i) + (4 - 5i) —
    # errored out (Wave 35 audit: complex 0/5 exact). "Express
    # 1/i in the form a + ib" also keeps its instruction tail.
    t = re.sub(r"\bin\s+the\s+form\s+a\s*\+\s*ib\b", "", t,
               flags=re.I)
    t = re.sub(r"\b(complex|number|find|calculate|evaluate|"
               r"simplify|express|the)\b",
               "", t, flags=re.I)
    t = re.sub(r"\b(conjugate|modulus|magnitude|argument|arg|abs)\s+of\b",
               "", t, flags=re.I)
    t = re.sub(r"\b(real|imaginary)\s+part\s+of\b", "", t, flags=re.I)
    return t.strip(" :?.")


def _to_sympy(text: str):
    """Convert 'i' notation to SymPy's I and parse."""
    t = re.sub(r"(?<![a-zA-Z])i(?![a-zA-Z])", "I", text)
    t = re.sub(r"(\d)\s*I\b", r"\1*I", t)
    t = re.sub(r"\)\s*I\b", r")*I", t)
    t = re.sub(r"\)\s*\(", ")*(", t)
    return parse_expression(t)


def solve_complex(question: str):
    q = question.strip()
    ql = q.lower()
    # Wave 156 (Wave 153 audit book-027): "If 2 - i√3 is a
    # root of x^2 + ax + b = 0, find a + b." Complex roots
    # of a real quadratic come in conjugate pairs, so the
    # other root is 2 + i√3: sum of roots 4 = -a, product
    # 4 + 3 = 7 = b, hence a + b = 3.
    _mr156 = re.search(
        r"(\d+(?:\.\d+)?)\s*[-−]\s*i\s*(?:√|sqrt)\s*"
        r"(\d+(?:\.\d+)?)", q)
    if _mr156 and "root" in ql and "ax + b" in ql \
            and re.search(r"a\s*\+\s*b", ql):
        _p = float(_mr156.group(1))
        _qq = float(_mr156.group(2))
        _a = -2 * _p
        _b = _p * _p + _qq
        return {"type": "complex", "op": "root_conjugate_ab",
                "answer": fmt_num(_a + _b),
                "steps": [
                    f"Complex roots come in conjugate "
                    f"pairs, so the other root is "
                    f"{fmt_num(_p)} + i√{fmt_num(_qq)}",
                    f"Sum of roots = 2 × {fmt_num(_p)} = "
                    f"{fmt_num(2 * _p)} = -a, so a = "
                    f"{fmt_num(_a)}",
                    f"Product of roots = {fmt_num(_p)}² + "
                    f"(√{fmt_num(_qq)})² = {fmt_num(_b)} "
                    f"= b",
                    f"a + b = {fmt_num(_a)} + "
                    f"{fmt_num(_b)} = {fmt_num(_a + _b)}"]}
    # Wave 156 (audit book-059): "(z - 1)/(z + 1) is
    # purely imaginary — what is |z|?" Purely imaginary
    # means the number plus its conjugate is 0, which
    # gives (z-1)(z̄+1) + (z̄-1)(z+1) = 0, i.e. |z|^2 = 1.
    if re.search(r"\(\s*z\s*-\s*1\s*\)\s*/\s*\(\s*z\s*"
                 r"\+\s*1\s*\)", ql) \
            and "purely imaginary" in ql and "|z|" in ql:
        return {"type": "complex", "op": "purely_imag_modulus",
                "answer": "1",
                "steps": [
                    "A purely imaginary number plus its "
                    "conjugate is 0.",
                    "(z - 1)/(z + 1) + (z̄ - 1)/(z̄ + 1) "
                    "= 0 gives |z|² - 1 = 0",
                    "|z|² = 1, so |z| = 1"]}
    # Wave 59: a bare power of i — "value of i^2". The generic
    # expression path returned the unevaluated "i**2".
    _mi59 = re.fullmatch(
        r"(?:what\s+is\s+)?(?:the\s+)?value\s+of\s+"
        r"i\s*\^\s*(\d+)\s*\??\s*\.?\s*", ql) or \
        re.fullmatch(r"i\s*\^\s*(\d+)\s*\??\s*", ql)
    if _mi59:
        _n59 = int(_mi59.group(1))
        _ans59 = ["1", "i", "-1", "-i"][_n59 % 4]
        return {"type": "complex", "op": "i_power",
                "answer": _ans59,
                "steps": [
                    "i^2 = -1, and the powers of i repeat "
                    "every 4: i, -1, -i, 1, ...",
                    f"i^{_n59} = {_ans59}"]}
    # Wave 38: "Multiply (1 + i) by (1 - i)" — the word form
    # has no operator for the parser; build the product from
    # the two factors directly.
    _mm = re.search(r"multiply\s+(.+?)\s+by\s+(.+?)\s*\.?\s*$",
                    q, re.I) or re.search(
                        r"product\s+of\s+(.+?)\s+and\s+(.+?)"
                        r"\s*\.?\s*$", q, re.I)
    if _mm:
        _f1 = _to_sympy(_mm.group(1))
        _f2 = _to_sympy(_mm.group(2))
        # Wave 148: word-harvested factors (free symbols —
        # see the guard below) are not complex numbers; fall
        # through to the guarded parse, which declines.
        if not _f1.free_symbols and not _f2.free_symbols:
            _prod = sp.expand(_f1 * _f2)
            steps = [
                f"Multiply out, using i^2 = -1: "
                f"({_mm.group(1).strip()}) × "
                f"({_mm.group(2).strip()})",
                f"= {_fmt_complex(_prod)}",
            ]
            return {"type": "complex", "op": "multiply",
                    "answer": _fmt_complex(_prod), "steps": steps}
    expr = _to_sympy(_extract_expr(q))
    # Wave 148: a complex-number expression has NO free
    # symbols — its only "variable" is i itself, which the
    # parse holds as SymPy's I constant. Any symbol in the
    # parse was harvested from the question's WORDS by the
    # implicit-multiplication parser ("(i)" -> I, "of" ->
    # o*f), and serving its expansion serves letter-soup as
    # an answer: the live benchmark's "Find: (i) 15% of 200
    # (ii) 3/5 of 45" came back "5400·f^2·i^2·o·(Mod(15·I,
    # o))" — three harvested letters, under the fallback
    # layer's letter-soup thresholds. Decline with the
    # soft-unknown (the calculus solver's prose guard uses
    # the same shape) and let the honest layers — multipart,
    # fallback, the one-line not-found — answer instead.
    if getattr(expr, "free_symbols", None):
        return {"type": "complex", "op": "unknown",
                "answer": "", "steps": []}

    if "conjugate" in ql:
        res = sp.conjugate(expr)
        steps = [f"Conjugate of {_fmt_complex(expr)}: change the sign of the "
                 "imaginary part.",
                 f"= {_fmt_complex(res)}"]
        return {"type": "complex", "op": "conjugate",
                "answer": _fmt_complex(sp.expand(res)), "steps": steps}
    if "modulus" in ql or "magnitude" in ql or "abs" in ql:
        a, b = sp.re(expr), sp.im(expr)
        res = sp.Abs(expr)
        steps = [
            f"Write as a + bi: a = {_fmt_complex(a)}, b = {_fmt_complex(b)}",
            f"Modulus = sqrt(a^2 + b^2) = sqrt({_fmt_complex(a)}^2 + {_fmt_complex(b)}^2)"
            f" = {_fmt_complex(res)}",
        ]
        # Wave 38: an irrational modulus also gets its decimal
        # (students check against 1.4142-style answers).
        _ans = _fmt_complex(res)
        if not res.is_rational:
            _ans = f"{_ans} ≈ {float(res):.4f}"
        return {"type": "complex", "op": "modulus",
                "answer": _ans, "value": float(res), "steps": steps}
    if "argument" in ql or re.search(r"\barg\b", ql):
        res = sp.arg(expr)
        steps = [
            f"Argument = atan2(Im, Re) for {_fmt_complex(expr)}",
            f"= {_fmt_complex(res)} radians ≈ {float(res):.4f} rad "
            f"({float(res) * 180 / 3.141592653589793:.2f}°)",
        ]
        return {"type": "complex", "op": "argument",
                "answer": f"{_fmt_complex(res)} rad ≈ {float(res):.4f}",
                "steps": steps}
    if "real part" in ql:
        return {"type": "complex", "op": "real_part",
                "answer": _fmt_complex(sp.re(expr)),
                "steps": [f"Real part of {_fmt_complex(expr)} is {_fmt_complex(sp.re(expr))}"]}
    if "imaginary part" in ql:
        return {"type": "complex", "op": "imaginary_part",
                "answer": _fmt_complex(sp.im(expr)),
                "steps": [f"Imaginary part of {_fmt_complex(expr)} is "
                          f"{_fmt_complex(sp.im(expr))}"]}

    res = sp.expand(expr)
    steps = [
        f"Work with i as the imaginary unit, i^2 = -1: {_fmt_complex(expr)}",
        "Expand and collect the real and imaginary parts.",
        f"= {_fmt_complex(res)}",
    ]
    return {"type": "complex", "op": "evaluate",
            "answer": _fmt_complex(res), "steps": steps}
