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
