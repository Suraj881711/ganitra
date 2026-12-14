"""Regression tests for math-symbol OCR cross-checking."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import question_reading


def test_math_tokens_preserve_high_impact_symbols():
    assert question_reading.math_tokens("−3 + 2.5 × √9 = 4^2") == [
        "-", "3", "+", "2.5", "*", "√", "9", "=", "4", "^", "2"
    ]


def test_equivalent_math_symbol_spellings_match():
    assert question_reading.math_token_conflicts(
        "−3 × 4 ≤ 12", "-3 * 4 <= 12") == []


def test_minus_to_plus_misread_is_flagged():
    conflicts = question_reading.math_token_conflicts(
        "−8 + 3", "+8 + 3")
    assert conflicts
    assert conflicts[0] == {"position": 1, "vision": "-", "ocr": "+"}


def test_missing_exponent_or_decimal_token_is_flagged():
    assert question_reading.math_token_conflicts(
        "x^2 + 3.5", "x + 35")


def test_helpers_never_expose_an_autocorrection_api():
    assert not hasattr(question_reading, "guess")
    assert not hasattr(question_reading, "correct_ocr")

def test_vision_parser_keeps_multiple_questions_separate():
    import gemini_vision
    out = gemini_vision._parse_reply(
        "QUESTION 1: Find 3/4 + 1/2.\n\n"
        "QUESTION 2: Solve x^2 - 9 = 0.\n"
        "UNSURE: exponent")
    assert out["outcome"] == "text"
    assert out["questions"] == [
        "Find 3/4 + 1/2.",
        "Solve x^2 - 9 = 0.",
    ]
    assert out["text"] == out["questions"][0]
    assert out["unsure"] == ["exponent"]


def test_vision_parser_preserves_unclear_marker_without_guessing():
    import gemini_vision
    out = gemini_vision._parse_reply(
        "QUESTION 1: Solve x + [[UNCLEAR]] = 7.\n"
        "UNSURE: missing coefficient")
    assert "[[UNCLEAR]]" in out["text"]
    assert out["unsure"] == ["missing coefficient"]


def test_vision_prompt_forbids_guessing_and_requests_diagrams():
    import gemini_vision
    assert "do NOT guess it" in gemini_vision._PROMPT
    assert "[[UNCLEAR]]" in gemini_vision._PROMPT
    assert "geometry figures" in gemini_vision._PROMPT
    assert "EVERY complete visible maths question" in gemini_vision._PROMPT
