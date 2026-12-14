"""Focused regression tests for Ganitra core priorities 1–5."""
import aiverify
import pytest
from solver.router import normalize_hinglish, solve_question


def test_mixed_hinglish_question_is_canonicalised():
    assert normalize_hinglish(
        "240 ka 15 pratishat kitna hai"
    ).strip() == "15% of 240"


def test_numeric_step_equations_are_checked():
    ok, reason = aiverify.step_check({
        "steps": ["2 + 2 = 5"],
        "answer": "Answer: 4",
    })
    assert not ok
    assert reason == "step_unbalanced"


def test_two_dice_sum_nine_uses_four_ordered_outcomes():
    result = solve_question(
        "What is the probability of getting a sum of 9 when two dice are thrown?"
    )
    assert result["answer"] == "1/9 ≈ 0.1111"
    assert "4/36" in result["steps"][-1]


def test_verifier_disabled_fails_closed(monkeypatch):
    monkeypatch.setenv("GANITRA_AIVERIFY", "0")
    called = []
    out = aiverify.verify_chain(
        "Find the HCF of 144 and 180",
        [("provider", lambda: called.append(True) or {
            "answer": "Answer: 36", "steps": ["HCF = 36"]})],
    )
    assert out is None
    assert called == []


def test_value_answer_without_working_is_rejected(monkeypatch):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    out = aiverify.verify_chain(
        "Find the HCF of 144 and 180",
        [("provider", lambda: {
            "answer": "Answer: 36", "steps": []})],
    )
    assert out is None


def test_deterministically_verified_answer_with_working_passes(monkeypatch):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    out = aiverify.verify_chain(
        "Find the HCF of 144 and 180",
        [("provider", lambda: {
            "answer": "Answer: 36", "steps": ["HCF(144, 180) = 36"]})],
    )
    assert out is not None
    assert out.get("ai_verification") == "deterministic"


def test_step_verifier_exception_fails_closed(monkeypatch):
    def broken_parser(_text):
        raise RuntimeError("simulated parser failure")

    monkeypatch.setattr(aiverify, "_numeric_side", broken_parser)
    ok, reason = aiverify.step_check({
        "steps": ["2 + 2 = 4"],
        "answer": "Answer: 4",
    })
    assert not ok
    assert reason == "step_check_error"


def test_verifier_understands_spelled_out_simple_interest_data():
    question = (
        "Find the simple interest on rupees five thousand "
        "at six percent per annum for three years"
    )
    result = {
        "answer": "Answer: 900",
        "steps": [
            "SI = (P × R × T) / 100",
            "SI = (5000 × 6 × 3) / 100 = 900",
        ],
    }
    assert aiverify.deterministic_check(question, result) == (
        "pass", "simple_interest"
    )


def test_orchestrator_keeps_latest_chat_context_oldest_first():
    from brain.orchestrator import prepare_turn

    history = [
        {"question": "third question", "answer": "third answer"},
        {"question": "second question", "answer": "second answer"},
        {"question": "first question", "answer": "first answer"},
    ]
    turn = prepare_turn(
        "iska next step samjhao", language="hinglish",
        student_class="10", history=history,
    )
    assert [item["question"] for item in turn["recent_context"]] == [
        "first question", "second question", "third question"
    ]
    assert turn["needs_context"] is True
    assert turn["student_class"] == 10
    assert turn["original_text"] == "iska next step samjhao"


def test_teacher_instruction_has_hinglish_and_class_contract():
    from brain.orchestrator import build_teacher_instruction

    instruction = build_teacher_instruction(
        language="hinglish", student_class=10, intent="solve"
    )
    assert "Roman Hindi/Hinglish" in instruction
    assert "Class 10" in instruction
    assert "Do not silently change numbers" in instruction
    assert "Never invent a verification claim" in instruction


def test_verifier_rejects_wrong_spelled_out_simple_interest_claim():
    question = (
        "Find the simple interest on rupees five thousand "
        "at six percent per annum for three years"
    )
    result = {
        "answer": "Answer: 901",
        "steps": ["SI = (5000 × 6 × 3) / 100 = 901"],
    }
    assert aiverify.deterministic_check(question, result) == (
        "fail", "simple_interest"
    )


def test_verifier_checks_total_amount_not_just_interest():
    question = (
        "Find the total amount under simple interest on rupees five thousand "
        "at six percent per annum for three years"
    )
    result = {
        "answer": "Answer: 5900",
        "steps": [
            "SI = (5000 × 6 × 3) / 100 = 900",
            "Amount = 5000 + 900 = 5900",
        ],
    }
    assert aiverify.deterministic_check(question, result) == (
        "pass", "simple_interest"
    )


def test_verifier_checks_two_numbers_after_word_normalization():
    question = (
        "Find two numbers whose sum is 27 and whose difference is 5."
    )
    good = {"answer": "16 and 11", "steps": ["16 + 11 = 27", "16 - 11 = 5"]}
    bad = {"answer": "15 and 12", "steps": ["15 + 12 = 27", "15 - 12 = 5"]}
    assert aiverify.deterministic_check(question, good) == (
        "pass", "two_numbers"
    )
    assert aiverify.deterministic_check(question, bad) == (
        "fail", "two_numbers"
    )


def test_sum_difference_word_problems_reach_applied_solver():
    for question, expected in (
        (
            "The sum of two numbers is 100 and their difference is 20. "
            "Find the numbers",
            "60 and 40",
        ),
        (
            "Find two numbers whose sum is 27 and whose difference is 5",
            "16 and 11",
        ),
    ):
        result = solve_question(question)
        assert result.get("op") == "sum_difference"
        assert result.get("answer") == expected
        assert len(result.get("steps", [])) >= 2



def test_roman_hindi_number_words_are_digitised_in_arithmetic_context():
    from deep_solve import digitise

    assert digitise("paanch aur teen ko jodo") == "5 aur 3 ko jodo"
    assert digitise("bees mein se saat ghatao") == "20 mein se 7 ghatao"
    assert digitise("paanch sau rupaye") == "500 rupaye"


def test_roman_hindi_number_words_do_not_rewrite_plain_commands():
    from deep_solve import digitise

    assert digitise("answer do") == "answer do"
    assert digitise("ek example do") == "ek example do"


def test_mensuration_unit_helper_does_not_append_units_to_prose():
    from solver.geometry import _wave140_with_unit

    question = "A right triangle has legs 6 cm and 8 cm"
    answer = "Yes, it is a right-angled triangle"
    assert _wave140_with_unit(question, "pythagoras_converse", answer) == answer
    assert _wave140_with_unit(
        "The sides of a triangle are in ratio 3:4:5 and perimeter 36 cm",
        "triangle_sides_ratio",
        "15",
    ) == "15 cm"


def test_negative_term_ap_sum_is_not_misread_as_plain_arithmetic():
    from api import _solve_friendly

    result = _solve_friendly(
        "Find the sum of the first 10 terms of the AP 8, 3, -2, ..."
    )
    assert result.get("answer") == "-145"
    assert result.get("op") == "ap_sum"


def test_cylinder_csa_uses_227_when_radius_implies_diameter_7():
    from api import _solve_friendly

    result = _solve_friendly(
        "Find the curved surface area of a cylinder of radius 3.5 cm "
        "and height 20 cm"
    )
    assert result.get("answer") == "440 cm²"
    assert any("22/7" in str(step) for step in result.get("steps") or [])


def test_line_through_intersection_with_parallel_constraint_is_solved():
    from api import _solve_friendly

    result = _solve_friendly(
        "Find the equation of the line through the intersection "
        "of x + y = 2 and 2x - y = 4 and parallel to 3x + y = 5"
    )
    assert result.get("answer") == "3x + y - 6 = 0"
    assert len(result.get("steps") or []) >= 2



def test_cuboid_lateral_surface_area_does_not_route_as_total_surface_area():
    from api import _solve_friendly

    result = _solve_friendly(
        "Find the lateral surface area of a cuboid of length 5 m, "
        "breadth 4 m and height 3 m"
    )
    assert result.get("op") == "cuboid lsa"
    assert result.get("answer") == "54 m²"


def test_lateral_cuboid_surface_area_does_not_use_total_area():
    question = (
        "Find the lateral surface area of a cuboid of length 5 m, "
        "breadth 4 m and height 3 m"
    )
    result = solve_question(question)
    assert result.get("op") == "cuboid lsa"
    assert result.get("answer") == "54 m²"
    assert "2h(l + b)" in " ".join(result.get("steps", []))


def test_cylinder_csa_uses_22_over_7_for_radius_3_5():
    from api import _solve_friendly

    result = _solve_friendly(
        "Find the curved surface area of a cylinder of radius 3.5 cm "
        "and height 20 cm"
    )
    assert result.get("op") == "cylinder csa"
    assert result.get("answer") == "440 cm²"
    assert any("22/7" in step for step in result.get("steps", []))


def test_ap_sum_with_negative_common_difference_uses_sequence_formula():
    from api import _solve_friendly

    result = _solve_friendly(
        "Find the sum of the first 10 terms of the AP 8, 3, -2, ..."
    )
    assert result.get("op") == "ap_sum"
    assert result.get("answer") == "-145"
    assert any("S_n" in step for step in result.get("steps", []))


def test_triangle_side_ratio_answer_keeps_length_unit():
    from solver.geometry import _wave140_with_unit

    question = (
        "The sides of a triangle are in the ratio 3:4:5 and its "
        "perimeter is 36 cm. Find the longest side"
    )
    assert _wave140_with_unit(question, "triangle_ratio", "15") == "15 cm"


def test_probability_of_two_dice_sum_nine_counts_four_outcomes():
    from api import _solve_friendly

    result = _solve_friendly(
        "What is the probability of getting a sum of 9 when two dice are thrown?"
    )
    assert result.get("answer") == "1/9 ≈ 0.1111"
    # Keep the public API contract semantic: wording may differ
    # between the dedicated solver and its answer adapter, but the
    # worked solution must expose the 4 favourable outcomes and 36
    # equally likely outcomes.
    steps_text = " ".join(result.get("steps", []))
    assert "4" in steps_text and "36" in steps_text

def test_two_dice_sum_nine_uses_four_of_thirty_six_outcomes():
    from api import _solve_friendly
    from solver.statistics import solve_statistics

    question = (
        "What is the probability of getting a sum of 9 "
        "when two dice are thrown?"
    )
    native = solve_statistics(question)
    assert native.get("answer") == "1/9 ≈ 0.1111"
    result = _solve_friendly(question)
    assert result.get("answer") == "1/9 ≈ 0.1111"
    assert any("4" in str(step) for step in result.get("steps") or [])



@pytest.mark.parametrize("question", [
    "What is 7 + 8?",
    "7 + 8 kya hai?",
    "7 + 8 क्या है?",
])
def test_wrong_final_answer_is_blocked_in_english_hinglish_and_hindi(
        monkeypatch, question):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    # The working is internally balanced, but the final claim is wrong.
    # The deterministic question-level check must veto it.
    candidate = {
        "answer": "Answer: 16",
        "steps": ["7 + 8 = 15"],
    }
    assert aiverify.deterministic_check(question, candidate) == (
        "fail", "arithmetic_chain"
    )
    served = aiverify.verify_chain(
        question, [("provider", lambda: candidate)]
    )
    assert served is None


def test_deterministic_verifier_exception_fails_closed(monkeypatch):
    def broken_check(_question, _claim):
        raise RuntimeError("simulated deterministic verifier failure")

    monkeypatch.setattr(aiverify, "_CHECKS", (broken_check,))
    assert aiverify.deterministic_check(
        "What is 7 + 8?", {"answer": "15"}
    ) == ("fail", "verification_check_error")


def test_alternative_linear_equation_method_agrees_with_primary():
    from api import _solve_friendly
    from solver.methods import alternate_methods

    question = "Solve 2*x + 3 = 7"
    primary = _solve_friendly(question)
    alternatives = alternate_methods(question, primary)
    assert primary.get("answer") in ("2", "x = 2")
    assert alternatives
    assert all(item.get("answer") == primary.get("answer")
               for item in alternatives)
    assert all(item.get("steps") for item in alternatives)


def test_alternative_method_answer_check_rejects_numeric_substring_match():
    from solver.methods import _answer_check

    assert not _answer_check("2", "12")
    assert _answer_check("0.5", "1/2")



def test_step_checker_does_not_hide_wrong_exact_equality_before_approximation():
    ok, reason = aiverify.step_check({
        "steps": ["2 + 2 = 5 ≈ 4"],
        "answer": "Answer: 4",
    })
    assert not ok
    assert reason == "step_unbalanced"


def test_step_checker_allows_standalone_approximation():
    ok, reason = aiverify.step_check({
        "steps": ["sqrt(2) ≈ 1.414"],
        "answer": "Answer: 1.414",
    })
    assert ok
    assert reason is None


def test_second_derivative_is_verified_symbolically():
    question = "Find the second derivative of x^3"
    good = {"answer": "Answer: 6*x", "steps": ["d2/dx2 (x^3) = 6*x"]}
    bad = {"answer": "Answer: 3*x^2", "steps": ["d2/dx2 (x^3) = 3*x^2"]}
    assert aiverify.deterministic_check(question, good) == (
        "pass", "derivative"
    )
    assert aiverify.deterministic_check(question, bad) == (
        "fail", "derivative"
    )


def test_multivariable_derivative_uses_the_explicit_variable():
    question = "Find the derivative of x^2*y with respect to y"
    good = {"answer": "Answer: x^2", "steps": ["d/dy (x^2*y) = x^2"]}
    assert aiverify.deterministic_check(question, good) == (
        "pass", "derivative"
    )


def test_definite_integral_is_checked_against_its_bounds():
    question = "Find the definite integral of x^2 from 0 to 1"
    good = {"answer": "Answer: 1/3", "steps": ["Integral = 1/3"]}
    bad = {"answer": "Answer: 1/2", "steps": ["Integral = 1/2"]}
    assert aiverify.deterministic_check(question, good) == (
        "pass", "integral"
    )
    assert aiverify.deterministic_check(question, bad) == (
        "fail", "integral"
    )


@pytest.mark.parametrize("question,answer,expected", [
    ("Find volume of cuboid with length 5 cm, breadth 4 cm and height 3 cm", "60 cm^3", "solid_mensuration"),
    ("Find total surface area of cuboid with length 5 cm, breadth 4 cm and height 3 cm", "94 cm^2", "solid_mensuration"),
    ("Find lateral surface area of cuboid with length 5 cm, breadth 4 cm and height 3 cm", "54 cm^2", "solid_mensuration"),
    ("Find volume of cylinder with radius 3 cm and height 5 cm", "141.3717 cm^3", "solid_mensuration"),
    ("Find curved surface area of cylinder with radius 3 cm and height 5 cm", "94.2478 cm^2", "solid_mensuration"),
    ("Find volume of cone with radius 3 cm and height 4 cm", "37.6991 cm^3", "solid_mensuration"),
    ("Find surface area of sphere with radius 3 cm", "113.0973 cm^2", "solid_mensuration"),
    ("Find volume of hemisphere with radius 3 cm", "56.5487 cm^3", "solid_mensuration"),
    ("Find sin 30 degrees", "1/2", "trigonometry"),
    ("Evaluate cos(60°)", "0.5", "trigonometry"),
    ("Calculate tan 45 degrees", "1", "trigonometry"),
])
def test_expert_reasoning_independently_recomputes_formulae(question, answer, expected):
    assert aiverify.deterministic_check(question, {"answer": answer}) == ("pass", expected)


@pytest.mark.parametrize("question,answer,expected", [
    ("Find volume of cuboid with length 5 cm, breadth 4 cm and height 3 cm", "94 cm^3", "solid_mensuration"),
    ("Find lateral surface area of cuboid with length 5 cm, breadth 4 cm and height 3 cm", "94 cm^2", "solid_mensuration"),
    ("Find curved surface area of cylinder with radius 3 cm and height 5 cm", "150.7964 cm^2", "solid_mensuration"),
    ("Find volume of cone with radius 3 cm and height 4 cm", "113.0973 cm^3", "solid_mensuration"),
    ("Find surface area of sphere with radius 3 cm", "56.5487 cm^2", "solid_mensuration"),
    ("Find sin 30 degrees", "0.6", "trigonometry"),
    ("Evaluate cos(60°)", "1", "trigonometry"),
    ("Calculate tan 45 degrees", "0", "trigonometry"),
])
def test_expert_reasoning_rejects_wrong_formula_or_value(question, answer, expected):
    assert aiverify.deterministic_check(question, {"answer": answer}) == ("fail", expected)


def test_expert_reasoning_does_not_guess_unlabelled_solid_dimensions():
    assert aiverify.deterministic_check(
        "Find volume of cylinder with dimensions 3, 4 and 5",
        {"answer": "141.3717"}) == ("none", None)


def test_expert_reasoning_leaves_symbolic_trig_ratio_to_topic_solver():
    assert aiverify.deterministic_check(
        "If sin A = 3/5, find cos A",
        {"answer": "4/5"}) == ("none", None)


@pytest.mark.parametrize(
    "question,required_phrase,forbidden_phrase",
    [
        (
            "Solve x^2 - 5x + 6 = 0 by completing the square",
            "complete the square",
            "quadratic formula",
        ),
        (
            "Solve x^2 - 5x + 6 = 0 by factorisation",
            "factorise the left side",
            "quadratic formula",
        ),
        (
            "Solve x^2 - 5x + 6 = 0 using the quadratic formula",
            "quadratic formula",
            "factorise the left side",
        ),
    ],
)
def test_quadratic_solver_honours_the_explicitly_requested_method(
    question, required_phrase, forbidden_phrase
):
    from solver.router import solve_question

    result = solve_question(question)
    joined = " ".join(result.get("steps") or []).lower()
    assert required_phrase in joined
    assert forbidden_phrase not in joined
    assert set(result.get("solutions") or []) == {"2", "3"}


def test_factorisation_request_falls_back_honestly_when_rational_factors_do_not_exist():
    from solver.router import solve_question

    result = solve_question(
        "Solve x^2 + 1 = 0 by factorisation"
    )
    joined = " ".join(result.get("steps") or []).lower()
    assert "does not split into rational linear factors" in joined
    assert "quadratic formula" in joined


def test_definite_integral_rejects_a_correct_value_mixed_with_a_wrong_claim():
    question = "Find the definite integral of x^2 from 0 to 1"
    mixed = {"answer": "Answer: 1/3 or 1/2"}
    assert aiverify.deterministic_check(question, mixed) == (
        "fail", "integral"
    )


def test_definite_integral_accepts_an_exact_symbolic_scalar_claim():
    question = "Find the definite integral of x^3 from 0 to 2"
    good = {"answer": "Answer: 4"}
    assert aiverify.deterministic_check(question, good) == (
        "pass", "integral"
    )


def test_derivative_at_point_rejects_conflicting_scalar_claims():
    question = "Find the derivative of x^3 at x = 2"
    mixed = {"answer": "Answer: 12 or 11"}
    assert aiverify.deterministic_check(question, mixed) == (
        "fail", "derivative"
    )
