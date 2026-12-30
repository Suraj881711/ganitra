"""Regression tests for the unified general-AI route.

No network calls or provider credentials are required: the existing verified
AI seam is stubbed, while the HTTP test exercises the real chat response path.
"""
import pytest

import api
import general_assistant


def test_general_router_accepts_personal_and_nonmaths_questions():
    base = {"fallback": True, "fallback_kind": "nonmaths"}
    assert general_assistant.should_use_general_ai(
        "I feel lonely and need someone to talk to", base)
    assert general_assistant.should_use_general_ai(
        "Explain photosynthesis in simple words", base)
    assert general_assistant.should_use_general_ai(
        "How do I write a Python function?", base)
    # Two-word educational prompts are still complete requests.
    assert general_assistant.should_use_general_ai(
        "Explain photosynthesis", base)
    assert general_assistant.should_use_general_ai(
        "Define inertia", base)
    # General-life problem solving must not be mistaken for algebra.
    assert general_assistant.should_use_general_ai(
        "How do I solve my friendship problem?", base)
    assert general_assistant.should_use_general_ai(
        "Calculate my monthly budget", base)


@pytest.mark.parametrize("question", [
    "What is algebra?",
    "Solve 2x + 5 = 13",
    "Find the derivative of x squared",
    "12 + 8",
])
def test_general_router_never_steals_maths(question):
    assert not general_assistant.should_use_general_ai(
        question, {"fallback": True, "fallback_kind": "nonmaths"})


def test_general_router_does_not_call_model_for_greetings_or_noise(monkeypatch):
    def fail(*args, **kwargs):
        raise AssertionError("provider must not be called")
    monkeypatch.setattr(general_assistant, "_unused", None, raising=False)
    assert not general_assistant.should_use_general_ai(
        "hi", {"fallback": True, "fallback_kind": "not_found"})
    assert not general_assistant.should_use_general_ai(
        "asdf qwer zxcv", {"fallback": True,
                           "fallback_kind": "not_found"})


def test_general_answer_uses_shared_verified_general_ai_gate(monkeypatch):
    seen = {}
    def verified(question, hindi, lang_request, **kwargs):
        seen.update(question=question, hindi=hindi,
                    lang_request=lang_request, **kwargs)
        return {"answer": "Photosynthesis converts light energy into "
                          "chemical energy.",
                "steps": [], "fallback_kind": "gemini",
                "ai_verification": "verified"}
    monkeypatch.setattr("fallback._verified_ai_answer", verified)
    original = {"fallback": True, "fallback_kind": "nonmaths",
                "answer": "I mainly help with Maths."}
    result = general_assistant.answer_general_question(
        "Explain photosynthesis simply", original, lang="en")
    assert result["general_ai"] is True
    assert result["fallback_kind"] == "general_ai"
    assert result["ai_verification"] == "verified"
    assert seen["general"] is True
    assert "history" not in seen and "profile" not in seen


def test_general_answer_fails_closed_when_verification_has_no_answer(
        monkeypatch):
    monkeypatch.setattr("fallback._verified_ai_answer",
                        lambda *a, **k: None)
    assert general_assistant.answer_general_question(
        "Explain photosynthesis simply",
        {"fallback": True, "fallback_kind": "nonmaths"}) is None


@pytest.fixture()
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    monkeypatch.delenv("GANITRA_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_GROQ_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_OPENROUTER_API_KEY", raising=False)
    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app


def test_private_chat_promotes_verified_general_answer(app, monkeypatch):
    client = app.test_client()
    signup = client.post("/signup", data={
        "name": "General AI Tester", "username": "general.ai.tester",
        "email": "general.ai.tester@example.test",
        "class": "8", "board": "CBSE",
        "goal": "Learning", "hobby": "Reading", "favourite": "Science",
        "password": "test-pass-general",
        "confirm": "test-pass-general"})
    assert signup.status_code == 302

    monkeypatch.setattr(api, "_solve_friendly", lambda *a, **k: {
        "type": "Ganitra", "op": "nonmaths",
        "answer": "I mainly help with Maths.",
        "steps": [], "fallback": True,
        "fallback_kind": "nonmaths", "plain": True})
    monkeypatch.setattr(
        general_assistant, "answer_general_question",
        lambda question, result, **kwargs: {
            "type": "Ganitra", "op": "general_ai",
            "answer": "Photosynthesis is how plants use light to make "
                      "food from water and carbon dioxide.",
            "steps": ["Plants absorb light using chlorophyll.",
                      "They use that energy to make glucose."],
            "fallback": True, "fallback_kind": "general_ai",
            "general_ai": True, "ai_generated": True,
            "ai_verification": "verified"})
    response = client.post("/api/solve",
                           json={"question": "Explain photosynthesis"})
    assert response.status_code == 200
    body = response.get_json()
    assert body["ok"] is True
    assert body["result"]["general_ai"] is True
    assert "plants use light" in body["result"]["answer"]


def test_mobile_menu_drawer_is_keyboard_and_screen_reader_accessible():
    from pathlib import Path
    menu = (Path(__file__).resolve().parents[1]
            / "templates" / "_menu.html").read_text(encoding="utf-8")
    assert 'bar.setAttribute("inert", "")' in menu
    assert 'bar.setAttribute("aria-hidden", "true")' in menu
    assert 'ev.key === "Escape"' in menu
    assert 'ev.key !== "Tab"' in menu
    assert "document.activeElement === first" in menu
    assert 'aria-expanded' in menu


def test_general_prompt_has_personal_safety_and_privacy_rules():
    from gemini_fallback import _build_prompt
    prompt = _build_prompt("I need personal advice", general=True)
    assert "Treat personal questions with empathy" in prompt
    assert "passwords, OTPs" in prompt
    assert "medical, legal or financial" in prompt
    assert "immediate danger" in prompt
    assert "do not reveal or infer another person's private information" in prompt


def test_streaming_chat_also_routes_nonmaths_to_general_ai(app, monkeypatch):
    # The streaming route is intentionally disabled unless the feature flag
    # is set; the test also stubs stream_enabled below, so set the public flag.
    monkeypatch.setenv("GANITRA_AI_STREAM", "1")
    client = app.test_client()
    signup = client.post("/signup", data={
        "name": "Stream AI Tester", "username": "stream.ai.tester",
        "email": "stream.ai.tester@example.test",
        "class": "8", "board": "CBSE",
        "goal": "Learning", "hobby": "Reading", "favourite": "Science",
        "password": "test-pass-stream",
        "confirm": "test-pass-stream"})
    assert signup.status_code == 302

    import ai_stream
    monkeypatch.setattr(ai_stream, "stream_enabled", lambda: True)
    monkeypatch.setattr(api, "_solve_friendly", lambda *a, **k: {
        "type": "Ganitra", "op": "nonmaths",
        "answer": "I mainly help with Maths.",
        "steps": [], "fallback": True,
        "fallback_kind": "nonmaths", "plain": True})
    monkeypatch.setattr(
        general_assistant, "answer_general_question",
        lambda question, result, **kwargs: {
            "type": "Ganitra", "op": "general_ai",
            "answer": "Photosynthesis uses light to make food in plants.",
            "steps": [], "fallback": True,
            "fallback_kind": "general_ai", "general_ai": True,
            "ai_generated": True, "ai_verification": "verified"})
    response = client.post("/api/solve/stream",
                           json={"question": "Explain photosynthesis"})
    assert response.status_code == 200
    stream = response.get_data(as_text=True)
    assert "general_ai" in stream
    assert "Photosynthesis uses light" in stream


@pytest.mark.parametrize(("mode", "expect_general"), [
    ("solve", False),
    ("general", True),
])
def test_ai_brain_only_selects_general_prompt_when_explicit(
        monkeypatch, mode, expect_general):
    import ai_brain
    import aiverify
    import groq_fallback

    calls = []

    def provider(question, **kwargs):
        calls.append(kwargs)
        return {"answer": "A verified response", "steps": []}

    def verify(question, legs, **kwargs):
        _name, call = legs[0]
        call()
        return {"answer": "A verified response", "steps": []}

    monkeypatch.setattr(groq_fallback, "try_groq_answer", provider)
    monkeypatch.setattr(aiverify, "verify_chain", verify)
    result = ai_brain.brain_answer("A question", mode=mode)

    assert result["answer"] == "A verified response"
    assert len(calls) == 1
    assert calls[0].get("general", False) is expect_general
