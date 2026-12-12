"""Wave 379: "f(x) = x^3 - 3x^2 + 2, find f'(x) and f'(2)" is
answered locally and instantly (verified by re-differentiation),
never falling into the AI chain / "Server is slow"."""

import time

from solver.calculus import solve_function_derivative
from solver.router import solve_question

EXPECTED = "f'(x) = 3·x^2 - 6·x; f'(2) = 0"


def test_exact_question_local_and_instant():
    t0 = time.monotonic()
    r = solve_question("f(x)=x^3-3x^2+2 f'(x) f'(2)")
    assert time.monotonic() - t0 < 2.0
    assert r["op"] == "function_derivative"
    assert r["answer"] == EXPECTED
    body = "\n".join(r["steps"])
    assert "Add the results: 3·x^2 - 6·x" in body
    assert "f'(2) = 3·(2)^2 - 6·(2) = 0" in body


def test_phrasing_variants():
    for q in (
            "If f(x) = x^3 - 3x^2 + 2, find f'(x) and f'(2)",
            "f(x) = x^3 - 3x^2 + 2 ka f'(x) aur f'(2) nikalo",
            "Find f'(x) and f'(2) if f(x)=x^3-3x^2+2",
            "f(x) = x³ - 3x² + 2, f′(x) aur f′(2) batao"):
        r = solve_question(q)
        assert r["answer"] == EXPECTED, q


def test_point_only_and_other_functions():
    assert solve_question(
        "f(x)=x^3-3x^2+2 find f'(2)")["answer"] == "f'(2) = 0"
    assert solve_question(
        "g(t) = t^2 + 5t, find g'(t) and g'(1)")["answer"] == \
        "g'(t) = 2·t + 5; g'(1) = 7"
    assert solve_question(
        "f(x) = e^x, find f'(x) and f'(0)")["answer"] == \
        "f'(x) = e^x; f'(0) = 1"
    assert solve_question(
        "f(x) = x^4, find f''(x) and f''(2)")["answer"] == \
        "f''(x) = 12·x^2; f''(2) = 48"


def test_other_asks_never_captured():
    for q in (
            "f(x) = x^3 - 3x^2 + 2, find the maximum value",
            "f(x) = x^2 - 5x + 6, solve f'(x) = 0",
            "f(x) = x^2, find the tangent at x = 1",
            "differentiate x^2 + 3x",
            "p(x) = x^2 + 2x, find p(2)"):
        assert solve_function_derivative(q) is None, q
    # ...and their existing routes still answer.
    assert solve_question("differentiate x^2 + 3x")["answer"] == \
        "2·x + 3"
    assert solve_question("2x + 3 = 11")["answer"] == "x = 4"
