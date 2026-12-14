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
