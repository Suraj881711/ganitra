"""Regression tests for Hindi / Hinglish support in Group AI."""
import groups
from langdetect_local import detect_language_confident, detect_language_request


def test_devanagari_hindi_is_detected():
    assert detect_language_confident("प्रकाश संश्लेषण क्या है?") == ("hi", True)


def test_roman_hinglish_is_detected():
    assert detect_language_confident("Photosynthesis kya hota hai?") == ("hi", True)


def test_group_name_call_honours_explicit_hindi_request(monkeypatch):
    seen = {}

    def fake_verified(question, hindi, lang_request, **kwargs):
        seen.update(question=question, hindi=hindi,
                    lang_request=lang_request, kwargs=kwargs)
        return None

    monkeypatch.setattr("fallback._looks_hindi", lambda _q: False)
    monkeypatch.setattr("fallback._verified_ai_answer", fake_verified)

    assert groups._named_answer(
        "Ganitra, answer in Hindi: what is photosynthesis?") is None
    assert seen["question"] == "what is photosynthesis"
    assert seen["hindi"] is True
    assert seen["lang_request"] == "hi"
    assert seen["kwargs"] == {"general": True}


def test_group_name_call_honours_hinglish_request(monkeypatch):
    seen = {}

    def fake_verified(question, hindi, lang_request, **kwargs):
        seen.update(question=question, hindi=hindi,
                    lang_request=lang_request)
        return None

    monkeypatch.setattr("fallback._looks_hindi", lambda _q: False)
    monkeypatch.setattr("fallback._verified_ai_answer", fake_verified)

    groups._named_answer("Ganitra, hinglish me samjhao, photosynthesis")
    assert seen["question"] == "photosynthesis"
    assert seen["hindi"] is True
    assert seen["lang_request"] == "hinglish"


def test_language_request_parser_keeps_english_override():
    parsed = detect_language_request(
        "Ganitra, English me batao, photosynthesis kya hota hai")
    assert parsed is not None
    assert parsed[0] == "en"


def test_group_solver_keeps_question_mark_before_language_suffix(monkeypatch):
    seen = {}

    def fake_solve(question, **kwargs):
        seen["question"] = question
        seen.update(kwargs)
        return {"answer": "ok"}

    monkeypatch.setattr("api._solve_friendly", fake_solve)
    assert groups._solve("What is 2+2? answer in Hindi") == {"answer": "ok"}
    assert seen["question"] == "What is 2+2?"
    assert seen["lang_request"] == "hi"
