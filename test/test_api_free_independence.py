"""API-free independence contract.

These tests deliberately remove every currently supported external AI key.
They prove provider adapters fail closed without making network requests, while
the deterministic maths engine remains importable and usable.
"""
import pytest


PROVIDER_KEYS = (
    "GANITRA_GEMINI_API_KEY",
    "GANITRA_GROQ_API_KEY",
    "GANITRA_OPENROUTER_API_KEY",
)


@pytest.fixture
def no_ai_provider_keys(monkeypatch):
    for name in PROVIDER_KEYS:
        monkeypatch.delenv(name, raising=False)


@pytest.mark.parametrize(
    "module_name,function_name",
    [
        ("gemini_fallback", "try_gemini_answer"),
        ("groq_fallback", "try_groq_answer"),
        ("openrouter_fallback", "try_openrouter_answer"),
    ],
)
def test_provider_adapters_return_none_without_keys_and_never_send_http(
        no_ai_provider_keys, monkeypatch, module_name, function_name):
    import importlib

    module = importlib.import_module(module_name)

    def forbidden_network(*args, **kwargs):
        raise AssertionError("API-free mode must not make an HTTP request")

    monkeypatch.setattr(module, "_post_json", forbidden_network)
    answer = getattr(module, function_name)(
        "Solve 2x + 3 = 11", lang="en")
    assert answer is None


def test_internal_arithmetic_solver_works_without_any_ai_provider(
        no_ai_provider_keys):
    from solver.arithmetic import solve_arithmetic

    result = solve_arithmetic("7 + 8")
    assert result
    assert "15" in str(result)


def test_general_assistant_degrades_honestly_without_provider_keys(
        no_ai_provider_keys):
    from general_assistant import answer_general_question

    result = answer_general_question(
        "Explain photosynthesis simply",
        {"fallback": True, "fallback_kind": "nonmaths",
         "answer": "I mainly help with Maths."},
        lang="en",
    )
    # General-language generation is currently provider-backed. In
    # API-free mode it must not invent a fabricated response.
    assert result is None



def test_external_ai_is_hard_disabled_even_when_keys_are_present(
        monkeypatch):
    import ai_provider_policy
    import gemini_fallback
    import groq_fallback
    import openrouter_fallback

    assert ai_provider_policy.EXTERNAL_AI_ENABLED is False
    for key in PROVIDER_KEYS:
        monkeypatch.setenv(key, "deliberately-not-a-real-key")

    def forbidden_network(*args, **kwargs):
        raise AssertionError("Ganitra internal-only mode attempted external AI")

    for module in (gemini_fallback, groq_fallback, openrouter_fallback):
        monkeypatch.setattr(module, "_post_json", forbidden_network)
        assert module.try_gemini_answer("Solve 2 + 2") is None if module is gemini_fallback else True
        if module is groq_fallback:
            assert module.try_groq_answer("Solve 2 + 2") is None
        if module is openrouter_fallback:
            assert module.try_openrouter_answer("Solve 2 + 2") is None


def test_streaming_provider_adapters_are_disabled(monkeypatch):
    import ai_provider_policy
    import gemini_fallback
    import groq_fallback
    import openrouter_fallback

    for key in PROVIDER_KEYS:
        monkeypatch.setenv(key, "deliberately-not-a-real-key")

    def forbidden_network(*args, **kwargs):
        raise AssertionError("Ganitra internal-only mode attempted streaming AI")

    for module in (gemini_fallback, groq_fallback, openrouter_fallback):
        monkeypatch.setattr(module, "_post_sse", forbidden_network)

    assert list(gemini_fallback.stream_gemini_answer("Explain algebra")) == []
    assert list(groq_fallback.stream_groq_answer("Explain algebra")) == []
    assert list(openrouter_fallback.stream_openrouter_answer("Explain algebra")) == []


def test_gemini_vision_is_disabled_without_external_api(monkeypatch):
    import ai_provider_policy
    import gemini_vision

    monkeypatch.setenv("GANITRA_GEMINI_API_KEY", "deliberately-not-a-real-key")
    with pytest.raises(gemini_vision.VisionUnavailable):
        gemini_vision.transcribe_detailed(b"not-an-image", "image/jpeg")
