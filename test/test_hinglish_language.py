"""Regression tests for first-class Roman Hindi / Hinglish handling."""
import pytest

from langdetect_local import (
    detect_language_confident,
    normalize_hinglish_text,
    normalize_hinglish_tokens,
)


@pytest.mark.parametrize("message", [
    "Mujhe algebra bilkul samajh nahi aa raha, easy tarike se samjhao.",
    "2x + 5 = 15 hai toh x ki value kaise niklegi?",
    "Maine 10 answer nikala hai, check karo sahi hai kya.",
    "Is question ko Hindi aur English mix karke samjhao.",
    "Pichhle wale question ka second step batao.",
    "Kal jo topic padha tha uska ek question do.",
    "muje ye equation nhi samaj aa rhi, plz samjao",
    "2x + 5 = 15 h toh x ki value kese niklegi",
])
def test_hinglish_messages_are_detected_as_hindi(message):
    code, solid = detect_language_confident(message)
    assert code == "hi"
    assert solid is True


def test_spelling_variants_normalise_to_same_language_markers():
    tokens = normalize_hinglish_tokens(
        "muje nhi samjao btao pichle waly")
    assert tokens == [
        "mujhe", "nahi", "samjhao", "batao", "pichhle", "wale"
    ]


def test_normalizer_preserves_math_and_canonicalises_chat_spelling():
    source = "muje 2x + 5 = 15 nhi samjao"
    assert normalize_hinglish_text(source) == (
        "mujhe 2x + 5 = 15 nahi samjhao"
    )


def test_english_question_does_not_become_hinglish():
    assert detect_language_confident(
        "Please solve this quadratic equation and explain the answer"
    ) == ("en", True)


def test_pure_math_does_not_trigger_language_switch():
    assert detect_language_confident("2x^2 - 5x + 3 = 0") == ("en", False)


def test_short_chat_spellings_are_canonicalised_consistently():
    assert normalize_hinglish_tokens("smjhao nhi btao plz kese") == [
        "samjhao", "nahi", "batao", "please", "kaise"
    ]
    assert detect_language_confident(
        "muje algebra smjhao plz"
    ) == ("hi", True)

