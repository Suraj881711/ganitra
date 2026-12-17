"""Focused routing and fail-closed tests for Ganitra's general AI path."""

import general_assistant


def _result(kind):
    return {"fallback_kind": kind, "answer": "No native answer."}


def test_routes_ordinary_non_maths_question_to_general_ai():
    assert general_assistant.should_use_general_ai(
        "Why does the sky look blue?", _result("nonmaths"))


def test_routes_personal_statement_without_question_mark():
    assert general_assistant.should_use_general_ai(
        "I am worried about my exams and need some guidance.",
        _result("not_found"))


def test_routes_science_question_but_not_maths_shaped_question():
    assert general_assistant.should_use_general_ai(
        "How do plants make their food?", _result("science"))
    assert not general_assistant.should_use_general_ai(
        "How do I solve 2x + 3 = 11?", _result("science"))


def test_does_not_send_native_maths_or_maths_shaped_misses_to_general_ai():
    assert not general_assistant.should_use_general_ai(
        "What is the derivative of x squared?", _result("not_found"))
    assert not general_assistant.should_use_general_ai(
        "Calculate 18 * 24", _result("unverified"))


def test_does_not_route_greetings_noise_or_native_answers():
    assert not general_assistant.should_use_general_ai(
        "Hello", _result("nonmaths"))
    assert not general_assistant.should_use_general_ai(
        "asdf qwer zxcv", _result("not_found"))
    assert not general_assistant.should_use_general_ai(
        "Why does the sky look blue?", {"op": "answer", "answer": "Because..."})


def test_rejects_unknown_fallback_kinds():
    assert not general_assistant.should_use_general_ai(
        "Why does the sky look blue?", _result("greeting"))


def test_general_answer_uses_verified_provider_gate(monkeypatch):
    import fallback

    calls = []
    candidate = {
        "answer": "Plants use sunlight to convert water and carbon dioxide "
                  "into glucose and oxygen.",
        "steps": [],
        "ai_verification": "sanity",
    }

    def fake_verified(question, hindi, lang_request, **kwargs):
        calls.append((question, hindi, lang_request, kwargs))
        return candidate

    monkeypatch.setattr(fallback, "_looks_hindi", lambda _q: False)
    monkeypatch.setattr(fallback, "_verified_ai_answer", fake_verified)

    answer = general_assistant.answer_general_question(
        "How do plants make their food?", _result("science"),
        lang="en", lang_request="en", student_class=7)

    assert answer["op"] == "general_ai"
    assert answer["fallback_kind"] == "general_ai"
    assert answer["general_ai"] is True
    assert answer["ai_generated"] is True
    assert answer["ai_verification"] == "sanity"
    assert calls == [(
        "How do plants make their food?", False, "en",
        {"general": True, "student_class": 7},
    )]


def test_general_answer_fails_closed_when_provider_or_verifier_has_no_answer(
        monkeypatch):
    import fallback

    monkeypatch.setattr(fallback, "_looks_hindi", lambda _q: False)
    monkeypatch.setattr(fallback, "_verified_ai_answer", lambda *a, **k: None)

    assert general_assistant.answer_general_question(
        "Why does the sky look blue?", _result("nonmaths")) is None


def test_general_answer_fails_closed_for_plain_or_unverified_candidate(
        monkeypatch):
    import fallback

    monkeypatch.setattr(fallback, "_looks_hindi", lambda _q: False)
    for candidate in (
        {"answer": "Maybe this is true.", "plain": True},
        {"answer": "A confident guess.", "fallback_kind": "unverified"},
        {"answer": ""},
    ):
        monkeypatch.setattr(
            fallback, "_verified_ai_answer",
            lambda *a, _candidate=candidate, **k: _candidate)
        assert general_assistant.answer_general_question(
            "Why does the sky look blue?", _result("nonmaths")) is None
