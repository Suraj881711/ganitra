"""Exact-root verification for Ganitra's lightweight quadratic route."""
from fractions import Fraction

from quadratic_fast import solve_strict_quadratic


def test_both_live_quadratic_spellings_return_all_verified_roots():
    for question in ("Solve x^2 - 5x + 6 = 0", "x^2-5x+6=0"):
        result = solve_strict_quadratic(question)
        assert result is not None
        assert result["answer"] == "x = 2, x = 3"
        assert result["verified"] is True
        roots = [Fraction(2), Fraction(3)]
        assert all(root * root - 5 * root + 6 == 0 for root in roots)
        assert len(result["steps"]) >= 7


def test_fast_path_declines_if_exact_substitution_fails(monkeypatch):
    import quadratic_fast

    monkeypatch.setattr(quadratic_fast, "isqrt", lambda _value: 0)
    assert solve_strict_quadratic("x^2 - 5x + 6 = 0") is None
