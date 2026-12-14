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

def test_exact_area_and_volume_unit_conversions():
    cases = [
        ("Convert 2 m^2 to cm^2", "20000 cm^2"),
        ("Convert 3 cm^2 to mm^2", "300 mm^2"),
        ("Convert 1 m^3 to cm^3", "1000000 cm^3"),
        ("Convert 2 m² to cm²", "20000 cm²"),
        ("Convert 1 m³ to cm³", "1000000 cm³"),
        ("Convert 1.5 L to ml", "1500 ml"),
        ("Convert 2500 ml to L", "2.5 L"),
    ]
    for question, answer in cases:
        claim = aiverify.extract_claim(answer, question)
        assert aiverify._check_unit_conversion(question, claim)[0] == "pass"
        assert aiverify.deterministic_check(
            question, {"answer": answer})[0] == "pass"


def test_wrong_area_and_volume_conversions_are_rejected():
    cases = [
        ("Convert 2 m^2 to cm^2", "200 cm^2"),
        ("Convert 1 m^3 to cm^3", "1000 cm^3"),
        ("Convert 1 L to ml", "1 ml"),
    ]
    for question, answer in cases:
        claim = aiverify.extract_claim(answer, question)
        assert aiverify._check_unit_conversion(question, claim)[0] == "fail"


def test_area_volume_and_length_dimensions_cannot_be_mixed():
    cases = [
        ("Convert 2 m^2 to cm", "200 cm"),
        ("Convert 2 m^3 to seconds", "2 seconds"),
    ]
    for question, answer in cases:
        claim = aiverify.extract_claim(answer, question)
        assert aiverify._check_unit_conversion(question, claim)[0] == "fail"

def test_each_deterministic_check_is_exception_safe_for_unrelated_age_question():
    question = ("Ten years ago, a father was twelve times as old "
                "as his son and ten years hence, he will be twice "
                "as old as his son. Find their present ages.")
    claim = aiverify.extract_claim(
        "The present ages are 34 and 12.", question)
    for check in aiverify._CHECKS:
        try:
            check(question, claim)
        except Exception as exc:
            raise AssertionError(
                f"{check.__name__} raised {type(exc).__name__}: {exc}"
            ) from exc


def test_each_deterministic_check_is_exception_safe_for_prose_question():
    question = "Euler kaun the?"
    claim = aiverify.extract_claim("Euler was a mathematician.", question)
    for check in aiverify._CHECKS:
        try:
            check(question, claim)
        except Exception as exc:
            raise AssertionError(
                f"{check.__name__} raised {type(exc).__name__}: {exc}"
            ) from exc

def test_final_answer_is_recalculated_against_arithmetic_question():
    assert aiverify.deterministic_check(
        "What is 7 + 8?", {"answer": "15"}) == (
            "pass", "arithmetic_chain")
    assert aiverify.deterministic_check(
        "What is 7 + 8?", {"answer": "16"}) == (
            "fail", "arithmetic_chain")


def test_wrong_intermediate_calculation_rejects_entire_answer():
    result = {
        "steps": ["7 + 8 = 16", "Therefore answer = 16"],
        "answer": "16",
    }
    assert aiverify.step_check(result) == (False, "step_unbalanced")


def test_equation_substitution_and_all_roots_are_required():
    question = "Solve x^2 - 4 = 0"
    assert aiverify._check_equation(
        question, {"values": [Fraction(2)], "expr": None,
                   "raw": "x = 2"})[0] == "fail"
    assert aiverify._check_equation(
        question, {"values": [Fraction(-2), Fraction(2)],
                   "expr": None, "raw": "x = -2, x = 2"})[0] == "pass"
    assert aiverify._check_equation(
        question, {"values": [Fraction(-2), Fraction(3)],
                   "expr": None, "raw": "x = -2, x = 3"})[0] == "fail"


def test_equation_with_non_finite_or_unresolved_roots_never_passes():
    verdict, check = aiverify._check_equation(
        "Solve sin(x) = 0",
        {"values": [Fraction(0)], "expr": None, "raw": "x = 0"})
    assert (verdict, check) == ("none", "equation_roots_incomplete")


def test_explicit_output_unit_dimension_mismatch_is_rejected():
    assert aiverify.unit_dimension_check(
        "Find the area of a rectangle", {"answer": "24 cm"}) == (
            "fail", "unit_dimension")
    assert aiverify.unit_dimension_check(
        "Find the area of a rectangle", {"answer": "24 cm^2"}) == (
            "pass", "unit_dimension")


def test_unreadable_or_missing_claim_cannot_pass_a_deterministic_check():
    assert aiverify.deterministic_check(
        "What is 7 + 8?", {"answer": "The answer is probably fifteen"}) == (
            "fail", "arithmetic_chain")

def test_hinglish_quantity_words_use_the_same_dimension_guard():
    cases = [
        ("Rectangle ka area nikalo", "24 cm", "fail"),
        ("Rectangle ka area nikalo", "24 cm^2", "pass"),
        ("Circle ka paridhi nikalo", "44 cm^2", "fail"),
        ("Speed kitni hai?", "20 kg", "fail"),
        ("Samay kitna lagega?", "5 metres", "fail"),
        ("Vajan kitna hai?", "5 seconds", "fail"),
    ]
    for question, answer, expected in cases:
        assert aiverify.unit_dimension_check(
            question, {"answer": answer})[0] == expected



def test_equation_function_atoms_extract_and_verify_complete_roots():
    from fallback import _extract_equation

    finite_cases = [
        ("Solve asin(x) = 0", Fraction(0)),
        ("Solve abs(x) = 0", Fraction(0)),
        ("Solve abs(2*x - 4) = 0", Fraction(2)),
        ("Solve ln(x) = 0", Fraction(1)),
    ]
    for question, root in finite_cases:
        assert _extract_equation(question) is not None
        verdict, check = aiverify._check_equation(
            question, {"values": [root], "expr": None, "raw": f"x = {root}"})
        assert (verdict, check) == ("pass", "equation")


def test_nested_and_function_to_function_equations_fail_closed_as_incomplete():
    from fallback import _extract_equation

    cases = [
        ("Solve sin(cos(x)) = 0", Fraction(157079632679, 100000000000)),
        ("Solve sin(x) = cos(x)", Fraction(785398163397, 1000000000000)),
    ]
    for question, root in cases:
        assert _extract_equation(question) is not None
        assert aiverify._check_equation(
            question, {"values": [root], "expr": None, "raw": f"x = {root}"}) == (
                "none", "equation_roots_incomplete")


def test_wrong_claimed_roots_fail_before_periodic_completeness_check():
    wrong = {"values": [Fraction(0)], "expr": None, "raw": "x = 0"}
    assert aiverify._check_equation("Solve cos(x) = 0", wrong) == (
        "fail", "equation")
    assert aiverify._check_equation("Solve sin(x) = 0", {
        "values": [Fraction(1)], "expr": None, "raw": "x = 1"}) == (
            "fail", "equation")


def test_correct_but_incomplete_periodic_roots_remain_unverified():
    cosine_root = Fraction(157079632679, 100000000000)
    assert aiverify._check_equation("Solve cos(x) = 0", {
        "values": [cosine_root], "expr": None, "raw": f"x = {cosine_root}"}) == (
            "none", "equation_roots_incomplete")
    assert aiverify._check_equation("Solve tan(x) = 0", {
        "values": [Fraction(0)], "expr": None, "raw": "x = 0"}) == (
            "none", "equation_roots_incomplete")


def test_existing_trig_equation_extraction_shapes_remain_supported():
    from fallback import _extract_equation

    for question in (
        "sin(x) = 0 solve karo",
        "sin(x) = 0 hal karo",
        "2sin(x) = 1",
        "sin^2(x) = 1",
        "cos(x) = 0",
        "tan(x) = 0",
    ):
        assert _extract_equation(question) is not None
