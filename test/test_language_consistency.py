"""Regression tests for language consistency and preference persistence."""
import pytest
from fallback import _ai_lang
from i18n import SUPPORTED_LANGS, explanation_for, get_strings

@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "language-consistency.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    application = create_app()
    application.config["TESTING"] = True
    return application.test_client()

def _has_script(text, low, high):
    return any(low <= ord(ch) <= high for ch in str(text or ""))

@pytest.mark.parametrize("lang,low,high", [
    ("hi", 0x0900, 0x097F), ("mr", 0x0900, 0x097F),
    ("bn", 0x0980, 0x09FF), ("ta", 0x0B80, 0x0BFF),
    ("te", 0x0C00, 0x0C7F),
])
def test_localised_explanations_exist_for_all_indic_languages(lang, low, high):
    text = explanation_for({"type": "geometry", "op": "area", "answer": "36 cm²"}, lang)
    assert "36 cm²" in text and _has_script(text, low, high)

def test_base_ui_keys_are_present_for_every_supported_language():
    english = get_strings("en")
    for lang in SUPPORTED_LANGS:
        strings = get_strings(lang)
        assert set(english).issubset(strings)
        assert all(str(strings[k]).strip() for k in english)

def test_ai_language_instruction_supports_all_locales():
    for lang in SUPPORTED_LANGS:
        assert _ai_lang(False, lang) == lang

def test_manual_language_preference_survives_english_input(client):
    client.get("/set-lang/mr")
    body = client.post("/api/solve", json={"question": "What is the sum of angles of a triangle?"}).get_json()
    assert body["ok"] and body["language"] == "mr"
    assert _has_script(body["explanation"], 0x0900, 0x097F)

def test_explicit_language_request_overrides_preference_for_one_response(client):
    client.get("/set-lang/mr")
    first = client.post("/api/solve", json={"question": "What is the sum of angles of a triangle? Answer in Bengali"}).get_json()
    assert first["language"] == "bn" and _has_script(first["explanation"], 0x0980, 0x09FF)
    second = client.post("/api/solve", json={"question": "What is the sum of angles of a triangle?"}).get_json()
    assert second["language"] == "mr" and _has_script(second["explanation"], 0x0900, 0x097F)


@pytest.mark.parametrize("lang,low,high", [
    ("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
    ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F),
])
def test_teach_me_has_localised_lines_for_every_supported_indic_language(lang, low, high):
    from i18n import teach_for
    for topic in ("algebra:equation", "algebra", "arithmetic",
                  "calculus", "trigonometry", "geometry", "statistics", "generic"):
        lines = teach_for({"type": topic.split(":")[0], "op": topic.split(":")[-1], "steps": ["step"]}, lang)
        assert lines, (lang, topic)
        assert all(any(low <= ord(ch) <= high for ch in line) for line in lines), (lang, topic, lines)


def test_roman_hindi_response_script_is_preserved():
    from langdetect_local import response_language
    assert response_language("mujhe 2+2 samjhao", "hi") == "hinglish"
    assert response_language("मुझे 2+2 समझाओ", "hi") == "hi"
    assert response_language("What is 2+2?", "hi") == "hi"

def test_explicit_hinglish_overrides_selected_hindi_script():
    from langdetect_local import response_language
    assert response_language("Solve 2+2", "hi", "hinglish") == "hinglish"

def test_hinglish_explanation_advice_and_teach_are_roman():
    from i18n import advice_for, explanation_for, teach_for
    result = {"type": "algebra", "op": "equation", "answer": "x = 4", "steps": ["Write in standard form"]}
    values = [explanation_for(result, "hinglish"), advice_for(result, "hinglish"), *teach_for(result, "hinglish")]
    assert values and all(values)
    assert not any(0x0900 <= ord(ch) <= 0x097F for value in values for ch in value)


def test_phase5_page_copy_is_translated_for_all_six_locales():
    from i18n import get_strings
    keys = ("notes_title", "saved_questions_title", "admin_analytics_title",
            "help_title", "about_title", "notes_load_failed",
            "saved_questions_empty", "admin_analytics_failed",
            "progress_assessment_revision", "progress_next_practice",
            "progress_source_practice_quiz", "forgot_title",
            "group_study_title", "owner_group_title", "welcome_headline")
    for lang in ("en", "hi", "bn", "mr", "ta", "te"):
        strings = get_strings(lang)
        assert all(strings.get(key) for key in keys), lang
    for lang, low, high in (("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
                            ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F)):
        strings = get_strings(lang)
        for key in keys:
            assert any(low <= ord(ch) <= high for ch in strings[key]), (lang, key)


@pytest.mark.parametrize("lang,low,high", [
    ("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
    ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F),
])
def test_chat_step_check_feedback_uses_selected_locale(lang, low, high):
    from stepcheck import step_check_result
    question = "Solve 2x + 3 = 11\nmy solution:\n2x + 3 = 11\n2x = 8\nx = 4"
    result = step_check_result(question, lang=lang)
    assert result and result.get("step_check")
    feedback = " ".join(str(x) for x in result.get("steps", []))
    assert any(low <= ord(ch) <= high for ch in feedback), (lang, feedback)

def test_chat_step_check_keeps_roman_hindi_when_selected():
    from stepcheck import step_check_result
    question = "Solve 2x + 3 = 11\nmy solution:\n2x + 3 = 11\n2x = 8\nx = 4"
    result = step_check_result(question, lang="hinglish")
    feedback = " ".join(str(x) for x in result.get("steps", []))
    assert "Maine tumhara solution" in feedback
    assert not any(0x0900 <= ord(ch) <= 0x097F for ch in feedback)


def test_fallback_greetings_nonmaths_and_science_follow_selected_locale():
    from fallback import with_fallback
    cases = [("hello", "greeting"),
             ("What is the capital of India?", "nonmaths"),
             ("What is speed of light?", "science")]
    for lang, low, high in (("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
                            ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F)):
        for question, kind in cases:
            result = with_fallback(question, {"op": "error"}, lang=lang)
            assert result.get("fallback_kind") == kind, (lang, question, result)
            text = str(result.get("answer", "")) + " " + " ".join(map(str, result.get("steps", [])))
            assert any(low <= ord(ch) <= high for ch in text), (lang, kind, text)


def test_saathi_supportive_reply_uses_selected_locale():
    from saathi import saathi_result
    question = "I feel stressed and anxious about my maths exam"
    for lang, low, high in (("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
                            ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F)):
        result = saathi_result(question, False, lang=lang)
        assert result and result.get("fallback_kind") == "saathi"
        answer = str(result.get("answer", ""))
        assert any(low <= ord(ch) <= high for ch in answer), (lang, answer)


def test_triangle_inequality_guard_uses_selected_locale():
    from fallback import with_fallback
    question = "A triangle has sides 2, 3 and 5"
    for lang, low, high in (("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
                            ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F)):
        result = with_fallback(question, {"op": "error"}, lang=lang)
        assert result.get("fallback_kind") == "wrong_question", (lang, result)
        answer = str(result.get("answer", ""))
        assert all(token in answer for token in ("2", "3", "5", "8")), answer
        assert any(low <= ord(ch) <= high for ch in answer), (lang, answer)


def test_common_algebra_step_templates_translate_without_changing_expressions():
    from steplang import translate_step
    samples = [
        "Simplify: 3x + 2x = 5x", "Combine like terms: 3x + 2x = 5x",
        "Expand: (x + 2)(x + 3)", "Factorise: x^2 + 5x + 6",
        "Using the formula: A = l * b", "Apply the formula: A = pi * r^2",
        "Take square root on both sides: x^2 = 25",
        "Square both sides: x = 5", "Find the LCM: 1/4 + 1/6",
        "Convert to decimal: 3/8", "The roots are: x = 2, x = 3",
        "Check: 2 * 3 = 6", "Therefore, x = 4",
        "Hence, area = 24", "So, y = 7",
    ]
    for lang, low, high in (("bn", 0x0980, 0x09FF), ("mr", 0x0900, 0x097F),
                            ("ta", 0x0B80, 0x0BFF), ("te", 0x0C00, 0x0C7F)):
        for source in samples:
            translated = translate_step(source, lang)
            assert any(low <= ord(ch) <= high for ch in translated), (lang, source, translated)
            for token in ("x", "5", "2", "3", "24", "7"):
                if token in source:
                    assert token in translated, (lang, source, translated, token)


def test_ai_instruction_distinguishes_hindi_devanagari_from_hinglish():
    from brain.orchestrator import build_teacher_instruction
    assert "Devanagari" in build_teacher_instruction(language="hi")
    assert "Roman Hindi/Hinglish" in build_teacher_instruction(language="hinglish")
    assert "Marathi" in build_teacher_instruction(language="mr")
    assert "Bengali" in build_teacher_instruction(language="bn")
    assert "Tamil" in build_teacher_instruction(language="ta")
    assert "Telugu" in build_teacher_instruction(language="te")

def test_clarification_prompts_follow_hindi_script_preference():
    from question_understanding import clarification_question
    analysis = {"missing_information": ["rectangle_dimensions"]}
    assert any(ch in clarification_question(analysis, language="hi")
               for ch in "आयताची") is False
    assert "आयत" in clarification_question(analysis, language="hi")
    assert "Rectangle" in clarification_question(analysis, language="hinglish")
