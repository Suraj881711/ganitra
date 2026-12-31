"""Hard-off transport tests: replaced seams must not bypass provider policy."""
import pytest

import ai_provider_policy


def test_all_provider_adapters_stay_off_even_with_replaced_transports(monkeypatch):
    import gemini_fallback
    import groq_fallback
    import openrouter_fallback
    import gemini_vision

    monkeypatch.setattr(ai_provider_policy, "EXTERNAL_AI_ENABLED", False)
    for key in (
        "GANITRA_GEMINI_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY",
        "GANITRA_GROQ_API_KEY", "GROQ_API_KEY",
        "GANITRA_OPENROUTER_API_KEY", "OPENROUTER_API_KEY",
    ):
        monkeypatch.setenv(key, "present-but-must-not-be-used")

    calls = []

    def forbidden(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("provider transport must remain unreachable")

    for module in (gemini_fallback, groq_fallback, openrouter_fallback):
        monkeypatch.setattr(module, "_post_json", forbidden)
        monkeypatch.setattr(module, "_post_sse", forbidden)

    assert gemini_fallback.try_gemini_answer("Explain gravity") is None
    assert groq_fallback.try_groq_answer("Explain gravity") is None
    assert openrouter_fallback.try_openrouter_answer("Explain gravity") is None
    assert list(gemini_fallback.stream_gemini_answer("Explain gravity")) == []
    assert list(groq_fallback.stream_groq_answer("Explain gravity")) == []
    assert list(openrouter_fallback.stream_openrouter_answer("Explain gravity")) == []
    with pytest.raises(gemini_vision.VisionUnavailable):
        gemini_vision.transcribe_detailed(b"not-an-image", "image/png")
    assert calls == []
