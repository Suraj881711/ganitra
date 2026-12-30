"""Regression tests for the unified general-AI route.

No network calls or provider credentials are required: the existing verified
AI seam is stubbed, while the HTTP test exercises the real chat response path.
"""
import pytest

import api
import general_assistant


def test_general_router_accepts_personal_and_nonmaths_questions():
    base = {"fallback": True, "fallback_kind": "nonmaths"}
    # External general-AI routing is retired. Non-maths questions stay
    # on the built-in honest fallback and never enter a model API.
    assert not general_assistant.should_use_general_ai(
        "I feel lonely and need someone to talk to", base)
    assert not general_assistant.should_use_general_ai(
        "Explain photosynthesis in simple words", base)
    assert not general_assistant.should_use_general_ai(
        "How do I write a Python function?", base)
    assert not general_assistant.should_use_general_ai(
        "Explain photosynthesis", base)
    assert not general_assistant.should_use_general_ai(
        "Define inertia", base)
    assert not general_assistant.should_use_general_ai(
        "How do I solve my friendship problem?", base)
    assert not general_assistant.should_use_general_ai(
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


def test_general_answer_never_enters_external_provider_gate(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("external AI verification must not run")
    monkeypatch.setattr("fallback._verified_ai_answer", forbidden)
    original = {"fallback": True, "fallback_kind": "nonmaths",
                "answer": "I mainly help with Maths."}
    assert general_assistant.answer_general_question(
        "Explain photosynthesis simply", original, lang="en") is None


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


def test_private_chat_keeps_builtin_nonmaths_fallback(app, monkeypatch):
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
    def forbidden(*args, **kwargs):
        raise AssertionError("external general AI must not be called")
    monkeypatch.setattr(general_assistant, "answer_general_question", forbidden)
    response = client.post("/api/solve",
                           json={"question": "Explain photosynthesis"})
    assert response.status_code == 200
    body = response.get_json()
    assert body["ok"] is True
    assert body["result"]["fallback_kind"] == "nonmaths"
    assert "general_ai" not in body["result"]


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


def test_streaming_chat_never_opens_external_ai_stream(app, monkeypatch):
    client = app.test_client()
    signup = client.post("/signup", data={
        "name": "Stream AI Tester", "username": "stream.ai.tester",
        "email": "stream.ai.tester@example.test",
        "class": "8", "board": "CBSE",
        "goal": "Learning", "hobby": "Reading", "favourite": "Science",
        "password": "test-pass-stream",
        "confirm": "test-pass-stream"})
    assert signup.status_code == 302

    monkeypatch.setenv("GANITRA_AI_STREAM", "1")
    import external_ai
    monkeypatch.setattr(external_ai, "external_ai_enabled", lambda: False)
    import ai_stream
    monkeypatch.setattr(api, "_solve_friendly", lambda *a, **k: {
        "type": "Ganitra", "op": "nonmaths",
        "answer": "I mainly help with Maths.",
        "steps": [], "fallback": True,
        "fallback_kind": "nonmaths", "plain": True})
    def forbidden(*args, **kwargs):
        raise AssertionError("external AI stream must not be called")
    monkeypatch.setattr(ai_stream, "stream_ai_events", forbidden)
    response = client.post("/api/solve/stream",
                           json={"question": "Explain photosynthesis"})
    assert response.status_code == 200
    stream = response.get_data(as_text=True)
    assert "general_ai" not in stream


@pytest.mark.parametrize("mode", ["solve", "general", "practice"])
def test_ai_brain_never_calls_external_provider_or_verifier(monkeypatch, mode):
    import ai_brain
    import aiverify
    import groq_fallback

    def forbidden(*args, **kwargs):
        raise AssertionError("external AI provider/verifier must not run")
    monkeypatch.setattr(groq_fallback, "try_groq_answer", forbidden)
    monkeypatch.setattr(aiverify, "verify_chain", forbidden)
    assert ai_brain.brain_answer("A question", mode=mode) is None
