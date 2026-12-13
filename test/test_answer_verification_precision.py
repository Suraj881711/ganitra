"""Regression tests for exact answer verification edge cases."""
from fractions import Fraction

import aiverify


def test_equation_requires_complete_finite_root_set():
    # x^2 - 5x + 6 has both roots 2 and 3; a correct subset is incomplete.
    assert aiverify._check_equation("Solve x^2 - 5*x + 6 = 0",
        {"values": [Fraction(2)], "expr": None, "raw": "x=2"})[0] == "fail"
    assert aiverify._check_equation("Solve x^2 - 5*x + 6 = 0",
        {"values": [Fraction(2), Fraction(3)], "expr": None,
         "raw": "x=2, x=3"})[0] == "pass"


def test_exact_length_unit_conversions():
    cases = [
        ("Convert 3 m to cm", "300 cm", Fraction(300)),
        ("Convert 250 cm into m", "2.5 m", Fraction(5, 2)),
        ("Convert 2 km to m", "2000 m", Fraction(2000)),
        ("Convert 90 km/h to m/s", "25 m/s", Fraction(25)),
        ("Convert 120 seconds to minutes", "2 minutes", Fraction(2)),
        ("Convert 1.5 kg to g", "1500 g", Fraction(1500)),
    ]
    for question, answer, expected in cases:
        claim = aiverify.extract_claim(answer, question)
        verdict, name = aiverify._check_unit_conversion(question, claim)
        assert (verdict, name) == ("pass", "unit_conversion")
        assert expected > 0


def test_wrong_or_unlabelled_conversion_is_rejected():
    q = "Convert 3 m to cm"
    for answer in ("30 cm", "300 mm", "300"):
        claim = aiverify.extract_claim(answer, q)
        assert aiverify._check_unit_conversion(q, claim)[0] == "fail"


def test_incompatible_conversion_dimensions_are_rejected():
    q = "Convert 3 m to seconds"
    claim = aiverify.extract_claim("3 seconds", q)
    assert aiverify._check_unit_conversion(q, claim) == (
        "fail", "unit_conversion_dimension")
