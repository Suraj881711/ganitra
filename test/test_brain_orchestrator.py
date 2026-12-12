"""Regression tests for Ganitra's central brain orchestration layer."""
from brain.orchestrator import (
    build_teacher_instruction,
    prepare_turn,
)


def test_turn_preparation_normalises_hinglish_without_losing_original():
    turn = prepare_turn("muje 2x + 5 = 15 nhi samjao", language="hi")
    assert turn["original_text"] == "muje 2x + 5 = 15 nhi samjao"
    assert "mujhe" in turn["normalized_text"]
    assert "nahi" in turn["normalized_text"]
    assert "2x + 5 = 15" in turn["normalized_text"]
    assert turn["intent"] == "solve"


def test_turn_preparation_detects_bare_followups():
    assert prepare_turn("galat hai, phir se karo")["intent"] == "redo"
    assert prepare_turn("samjhao na")["intent"] == "explain"


def test_turn_preparation_preserves_context_bounded_and_clean():
    # Chat session history is newest-first.
    history = [
        {"question": "Q2", "answer": "A2"},
        {"question": "Q1", "result": {"answer": "A1"}},
    ]
    turn = prepare_turn(
        "pichhle wale ka answer batao",
        student_class="10",
        history=history,
    )
    assert turn["student_class"] == 10
    assert turn["needs_context"] is True
    assert turn["recent_context"] == [
        {"question": "Q1", "answer": "A1"},
        {"question": "Q2", "answer": "A2"},
    ]


def test_turn_preparation_rejects_invalid_class_and_limits_message():
    turn = prepare_turn("x" * 9000, student_class="99")
    assert turn["student_class"] is None
    assert len(turn["original_text"]) == 8000


def test_teacher_contract_requires_reasoning_and_honest_clarification():
    prompt = build_teacher_instruction(
        language="hinglish", student_class=8, intent="solve")
    assert "Roman Hindi/Hinglish" in prompt
    assert "Class 8" in prompt
    assert "Do not silently change numbers" in prompt
    assert "ask one focused clarification" in prompt
    assert "pretend an unchecked answer is certain" in prompt


def test_turn_plan_is_specific_to_solve_intent():
    turn = prepare_turn("2x + 5 = 15 samjhao", language="hinglish")
    assert turn["intent"] == "solve"
    assert "solve_deterministically" in turn["plan"]
    prompt = build_teacher_instruction(
        language="hinglish", student_class=10,
        intent=turn["intent"], plan=turn["plan"])
    assert "Current intent: solve" in prompt
    assert "solve_deterministically" in prompt


def test_misspelled_hinglish_practice_request_is_not_a_generic_question():
    turn = prepare_turn(
        "12th class ke kuch qustin milinge solve karane ke liye")
    assert turn["intent"] == "practice"
    assert "verify_each_question_and_answer" in turn["plan"]


def test_student_work_check_uses_natural_hinglish_phrasing():
    for message in (
        "Maine 10 answer nikala hai, check karo sahi hai kya",
        "Mera answer 10 hai, sahi hai kya check karo",
        "meri galti kahan hai",
    ):
        assert prepare_turn(message)["intent"] == "check_work"


def test_concept_and_calculation_intents_do_not_collide():
    assert prepare_turn("fraction samjhao")["intent"] == "learn_concept"
    assert prepare_turn("what is 2 + 2?").get("intent") == "solve"
    assert prepare_turn("2x + 5 = 15 samjhao")["intent"] == "solve"


def test_context_reference_markers_cover_common_followups():
    assert prepare_turn("ye wala phir se samjhao")["needs_context"] is True
    assert prepare_turn("last one again").get("needs_context") is True
