"""Runtime regression: no external AI API can be called by Ganitra."""
import pytest

import ai_brain
import ai_stream
import external_ai
import fallback
import general_assistant
import gemini_vision


def test_external_ai_is_hard_disabled_even_when_keys_are_configured(monkeypatch):
    for key in (
        "GANITRA_GEMINI_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY",
        "GANITRA_GROQ_API_KEY", "GROQ_API_KEY",
        "GANITRA_OPENROUTER_API_KEY", "OPENROUTER_API_KEY",
    ):
        monkeypatch.setenv(key, "test-secret")
    assert external_ai.EXTERNAL_AI_ENABLED is False
    assert external_ai.external_ai_enabled() is False


def test_verified_provider_chain_does_not_enter_any_provider(monkeypatch):
    calls = []
    def forbidden(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("provider leg must never be entered")
    for name in ("_gemini_answer", "_groq_answer", "_openrouter_answer"):
        monkeypatch.setattr(fallback, name, forbidden)
    assert fallback._verified_ai_answer(
        "Explain photosynthesis", False, None, general=True) is None
    assert calls == []


def test_general_assistant_does_not_route_to_external_ai(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("general provider gate must not run")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = {"fallback": True, "fallback_kind": "nonmaths"}
    assert not general_assistant.should_use_general_ai(
        "Explain photosynthesis", result)
    assert general_assistant.answer_general_question(
        "Explain photosynthesis", result) is None


def test_ai_brain_and_streaming_are_disabled():
    assert ai_brain.brain_answer("Solve 2x + 5 = 13") is None
    events = ai_stream.stream_ai_events("Explain photosynthesis", False)
    with pytest.raises(StopIteration) as stopped:
        next(events)
    assert stopped.value.value is None


def test_gemini_vision_does_not_send_request_with_a_configured_key(monkeypatch):
    monkeypatch.setenv("GANITRA_GEMINI_API_KEY", "test-secret")
    calls = []
    monkeypatch.setattr(gemini_vision, "_post_json",
                        lambda *a, **k: calls.append((a, k)))
    with pytest.raises(gemini_vision.VisionUnavailable):
        gemini_vision.transcribe_detailed(b"fake image bytes", "image/png")
    assert calls == []


def test_builtin_solver_answers_without_provider_calls(monkeypatch):
    from solver.router import solve_question

    def forbidden(*args, **kwargs):
        raise AssertionError("native maths must not call external AI")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = solve_question(
        "normal distribution mean 100 sd 15, P(X > 130)")
    assert isinstance(result, dict)
    assert result.get("value") == pytest.approx(0.0228, abs=0.0001)
    assert result.get("steps")



def test_chat_endpoint_uses_local_knowledge_without_provider_calls(
        monkeypatch, tmp_path):
    from app import create_app

    calls = []
    def forbidden(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("external AI provider must never be called")

    for name in ("_gemini_answer", "_groq_answer", "_openrouter_answer"):
        monkeypatch.setattr(fallback, name, forbidden)
    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()
    response = client.post(
        "/api/solve", json={"question": "What is the capital of India?"})
    assert response.status_code == 200
    result = response.get_json()["result"]
    assert "New Delhi" in result["answer"]
    assert result["fallback_kind"] == "local_intelligence"
    assert calls == []
