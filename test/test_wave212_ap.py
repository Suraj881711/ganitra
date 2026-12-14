"""Regression coverage for signed terms in Wave 212 AP sums."""

from api import _solve_friendly


def test_ap_sum_keeps_negative_signs_when_finding_term_count():
    result = _solve_friendly(
        "Find the sum of the first 10 terms of the AP 8, 3, -2, ...")
    assert result and result.get("answer") == "-145"
    assert any("d = -5" in str(step)
               for step in result.get("steps", []))
    assert any("-145" in str(step)
               for step in result.get("steps", []))
