"""Regression tests for fail-safe question understanding and transcription review."""
import pytest

from question_understanding import (
    analyze_question,
    clarification_question,
    compare_transcriptions,
)


@pytest.mark.parametrize(
    "prompt, action",
    [
        ("Find 25% of 240", "solve"),
        ("x^2 - 5x + 6 = 0 solve step by step", "solve"),
        ("Explain fractions in Hinglish", "explain"),
        ("Prove that 2 is the only even prime", "prove_or_check"),
        ("Draw graph of y = 2x + 1", "visualise"),
        ("sin 30 degree ka value nikalo", "solve"),
    ],
)
def test_detects_student_intent(prompt, action):
    assert analyze_question(prompt)["action"] == action


def test_preserves_signed_decimal_fraction_and_measurement_values():
    result = analyze_question(
        "A tank has -2.5 m water, add 3/4 m; at least 2 m. Show steps with units"
    )
    assert "-2.5 m" in result["quantities"]
    assert "3/4" in result["quantities"]
    assert result["conditions"]
    assert "steps" in result["requested_outputs"]
    assert "units" in result["requested_outputs"]


def test_missing_rectangle_dimensions_triggers_focused_clarification():
    result = analyze_question("Find area of a rectangle")
    assert result["needs_clarification"] is True
    assert clarification_question(result) == (
        "Please provide the rectangle's length and breadth."
    )


def test_complete_rectangle_does_not_trigger_clarification():
    result = analyze_question(
        "Find area of rectangle with length 8 cm and breadth 5 cm"
    )
    assert result["needs_clarification"] is False


def test_short_context_reference_requires_history():
    result = analyze_question("Explain this")
    assert result["missing_information"] == ["referenced_context"]
    assert clarification_question(result) is not None


def test_context_reference_is_allowed_when_history_exists():
    result = analyze_question("Explain this", history_available=True)
    assert result["needs_clarification"] is False


def test_transcription_mismatch_blocks_automatic_solving():
    result = compare_transcriptions("3 - 2 = 1", "3 + 2 = 5")
    assert result["agreement"] is False
    assert result["needs_student_confirmation"] is True
    assert result["conflicts"]


@pytest.mark.parametrize(
    "first, second",
    [
        ("", "3 + 2 = 5"),
        ("3 + 2 = 5", ""),
        (None, "3 + 2 = 5"),
        ("3 + 2 = 5", None),
    ],
)
def test_missing_transcription_never_counts_as_agreement(first, second):
    result = compare_transcriptions(first, second)
    assert result["agreement"] is False
    assert result["needs_student_confirmation"] is True


def test_matching_transcriptions_can_proceed_to_later_verification():
    result = compare_transcriptions("3 + 2 = 5", "3 + 2 = 5")
    assert result["agreement"] is True
    assert result["needs_student_confirmation"] is False
