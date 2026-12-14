import pytest

from question_understanding import (
    analyze_question, clarification_question, compare_transcriptions,
)


@pytest.mark.parametrize("text,expected", [
    ("Find 25% of 240", "solve"),
    ("x^2 - 5x + 6 = 0 solve step by step", "solve"),
    ("Explain fractions in Hinglish", "explain"),
    ("Prove that 2 is the only even prime", "prove_or_check"),
    ("Draw graph of y = 2x + 1", "visualise"),
])
def test_action_detection(text, expected):
    assert analyze_question(text)["action"] == expected


def test_preserves_signed_values_units_conditions_and_outputs():
    result = analyze_question(
        "A tank has -2.5 m water, add 3/4 m; at least 2 m. Show steps with units"
    )
    assert "-2.5 m" in result["quantities"]
    assert any(value.startswith("3/4") for value in result["quantities"])
    assert result["conditions"]
    assert "steps" in result["requested_outputs"]
    assert "units" in result["requested_outputs"]


def test_rectangle_missing_dimensions_requests_clarification():
    result = analyze_question("Find area of a rectangle")
    assert result["needs_clarification"] is True
    assert clarification_question(result) == "Please provide the rectangle's length and breadth."


def test_complete_rectangle_is_not_marked_ambiguous():
    result = analyze_question("Find area of rectangle with length 8 cm and breadth 5 cm")
    assert result["needs_clarification"] is False


def test_ambiguous_short_followup_without_history():
    result = analyze_question("Explain this")
    assert result["missing_information"] == ["referenced_context"]


def test_contextual_followup_does_not_ask_when_history_exists():
    result = analyze_question("Explain this", history_available=True)
    assert result["needs_clarification"] is False


def test_transcription_disagreement_blocks_automatic_solve():
    result = compare_transcriptions("3 - 2 = 1", "3 + 2 = 5")
    assert result["agreement"] is False
    assert result["needs_student_confirmation"] is True


def test_solve_and_explain_is_a_combined_request_not_ambiguity():
    result = analyze_question("Solve and explain 2x + 3 = 7")
    assert result["action"] == "solve"
    assert result["needs_clarification"] is False
    assert result["actions_detected"] == ["solve", "explain"]


def test_circle_area_without_measurement_requests_clarification():
    result = analyze_question("Find area of a circle")
    assert result["missing_information"] == ["circle_radius_or_diameter"]


def test_transcription_failure_is_fail_closed():
    result = compare_transcriptions("", "3 + 2 = 5")
    assert result["agreement"] is False
    assert result["needs_student_confirmation"] is True


def test_turn_planner_routes_missing_geometry_data_to_clarification():
    from brain.orchestrator import prepare_turn
    turn = prepare_turn("Find area of a rectangle", language="en")
    assert turn["intent"] == "clarify"
    assert turn["question_analysis"]["missing_information"] == [
        "rectangle_dimensions"
    ]


def test_turn_planner_keeps_complete_geometry_question_solvable():
    from brain.orchestrator import prepare_turn
    turn = prepare_turn(
        "Find area of rectangle with length 8 cm and breadth 5 cm",
        language="en",
    )
    assert turn["intent"] == "solve"
    assert turn["question_analysis"]["needs_clarification"] is False


@pytest.mark.parametrize("language,low,high", [
    ("mr", 0x0900, 0x097F),
    ("bn", 0x0980, 0x09FF),
    ("ta", 0x0B80, 0x0BFF),
    ("te", 0x0C00, 0x0C7F),
])
def test_clarification_uses_selected_indian_language_script(language, low, high):
    analysis = analyze_question("Find area of a rectangle")
    prompt = clarification_question(analysis, language=language)
    assert prompt
    assert any(low <= ord(char) <= high for char in prompt)


def test_equation_construction_is_not_misread_as_missing_equation():
    result = analyze_question(
        "Find the equation of a line with slope -2 and y-intercept 5"
    )
    assert result["needs_clarification"] is False


def test_value_of_parameter_with_given_coordinates_is_not_ambiguous():
    result = analyze_question(
        "Find the value of k for which points (1, 2), (3, 4) and (5, k) are collinear"
    )
    assert result["needs_clarification"] is False


def test_mcq_distractor_does_not_trigger_circle_measurement_clarification():
    result = analyze_question(
        "Which of the following is the quadratic formula used for? "
        "(A) Area of a circle (B) Roots of a quadratic equation "
        "(C) Volume of a cube (D) Speed of a train"
    )
    assert result["needs_clarification"] is False


def test_solve_equation_without_any_equation_still_requests_clarification():
    result = analyze_question("Solve the equation")
    assert result["missing_information"] == ["equation"]


def test_turn_planner_keeps_line_equation_construction_on_solver_path():
    from brain.orchestrator import prepare_turn

    turn = prepare_turn(
        "Find the equation of a line with slope -2 and y-intercept 5"
    )
    assert turn["intent"] == "solve"
    assert turn["question_analysis"]["needs_clarification"] is False


def test_turn_planner_keeps_given_parameter_problem_on_solver_path():
    from brain.orchestrator import prepare_turn

    turn = prepare_turn(
        "Find the value of k for which points (1, 2), (3, 4) and (5, k) are collinear"
    )
    assert turn["intent"] == "solve"


def test_turn_planner_does_not_derive_missing_geometry_from_mcq_distractor():
    from brain.orchestrator import prepare_turn

    turn = prepare_turn(
        "Which of the following is the quadratic formula used for? "
        "(A) Area of a circle (B) Roots of a quadratic equation "
        "(C) Volume of a cube (D) Speed of a train"
    )
    assert turn["intent"] != "clarify"


def test_extracts_labelled_multi_part_questions_and_preserves_original():
    source = (
        "Answer both parts:\n"
        "(a) Find 2 + 3.\n"
        "(b) Explain why 5 is prime."
    )
    result = analyze_question(source)
    assert result["is_multi_part"] is True
    assert result["subquestions"] == [
        "Find 2 + 3.", "Explain why 5 is prime."
    ]
    assert result["source_text"] == source.replace("\n", " ")


def test_does_not_split_unlabelled_expression_or_inline_values():
    result = analyze_question("Find x when x = 2 and y = 3")
    assert result["is_multi_part"] is False
    assert result["subquestions"] == []


def test_teacher_instruction_preserves_and_orders_labelled_subquestions():
    from brain.orchestrator import build_teacher_instruction

    analysis = analyze_question(
        "Answer both parts:\\n(a) Find 2 + 3.\\n(b) Explain why 5 is prime."
    )
    instruction = build_teacher_instruction(
        language="en", question_analysis=analysis
    )
    assert "answer each one separately and in the original order" in instruction
    assert "Find 2 + 3." in instruction
    assert "Explain why 5 is prime." in instruction


@pytest.mark.parametrize("text,missing", [
    ("Rectangle ka area nikalo", "rectangle_dimensions"),
    ("Circle ka area batao", "circle_radius_or_diameter"),
    ("Solve 2x + 3", "equation"),
    ("x ki value nikalo", "equation_or_expression"),
    ("In dono mein kaun bada hai?", "comparison_values"),
])
def test_hinglish_missing_data_is_identified(text, missing):
    result = analyze_question(text)
    assert missing in result["missing_information"]
    assert result["needs_clarification"] is True


def test_hinglish_rectangle_with_dimensions_is_not_blocked():
    result = analyze_question("Rectangle ka area nikalo length 8 cm aur width 5 cm")
    assert result["needs_clarification"] is False


def test_arithmetic_expression_without_variable_remains_solvable():
    result = analyze_question("Solve 2 + 3")
    assert result["needs_clarification"] is False


@pytest.mark.parametrize("text,missing", [
    ("आयत का क्षेत्रफल निकालो", "rectangle_dimensions"),
    ("वृत्त का क्षेत्रफल बताओ", "circle_radius_or_diameter"),
    ("x का मान निकालो", "equation_or_expression"),
])
def test_devanagari_question_patterns_request_missing_information(text, missing):
    result = analyze_question(text)
    assert missing in result["missing_information"]


def test_complete_linear_inequality_does_not_request_missing_equation():
    result = analyze_question("Solve 4x + 3 < 6x + 7")
    assert result["needs_clarification"] is False
    assert "equation" not in result["missing_information"]


def test_complete_greater_equal_inequality_does_not_request_missing_equation():
    result = analyze_question("Solve 2x - 5 >= 9")
    assert result["needs_clarification"] is False
    assert "equation" not in result["missing_information"]
