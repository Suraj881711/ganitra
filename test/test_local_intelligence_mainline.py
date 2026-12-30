"""Offline intelligence and provider-shutdown contract for mainline."""

import pytest

import ai_provider_policy
import fallback
import groups
from local_intelligence import answer_local


def test_exact_hinglish_quadratic_roots_request():
    from quadratic_fast import solve_strict_quadratic

    result = solve_strict_quadratic(
        "x^2 - 5x + 6 = 0 ke roots batao")
    assert result is not None
    assert result["answer"] == "x = 2, x = 3"


def test_exact_hinglish_sum_and_difference_problem():
    result = answer_local(
        "do sankhyaon ka yog 20 hai aur antar 4 hai, sankhyaen batao")
    assert result is not None
    assert result["answer"] == "12, 8"
    assert "x + y" in " ".join(result["steps"])


def test_exact_hinglish_train_delay_problem():
    result = answer_local(
        "A train ki speed 60 km/h hai, 45 min late hai, "
        "240 km distance ko 3 hours mein cover karne ke liye "
        "kitni speed chahiye?")
    assert result is not None
    assert result["answer"] == "80 km/h"
    assert result["verified"] is True


def test_exact_multipart_circle_area_and_circumference():
    result = answer_local(
        "Circle ka radius r=7 hai. Area aur circumference batao, pi=22/7.")
    assert result is not None
    assert "Area = 154" in result["answer"]
    assert "Circumference = 44" in result["answer"]
    assert len(result["steps"]) == 2


def test_provider_policy_is_hard_off():
    assert ai_provider_policy.EXTERNAL_AI_ENABLED is False


def test_local_word_problem_is_reachable_from_private_fallback():
    result = fallback.fallback_answer(
        "train ki speed 60 hai aur 3 ghante chali toh kitni dur gayi")
    assert result["answer"] == "180 km"
    assert result["fallback_kind"] == "local_intelligence"
    assert result["steps"]


def test_local_general_school_knowledge_is_reachable_without_provider(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("provider verification must not be called")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = fallback.fallback_answer("What is the capital of India?")
    assert result["fallback_kind"] == "local_intelligence"
    assert "New Delhi" in result["answer"]


def test_group_name_call_uses_offline_school_knowledge(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("group name-call must not enter provider chain")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    result = groups._named_answer("Ganitra, what is the capital of India?")
    assert result is not None
    assert "New Delhi" in result["answer"]


def test_local_knowledge_supports_english_hinglish_and_devanagari():
    english = answer_local("What is gravity?", include_general=True)
    roman = answer_local("Gravity kya hoti hai?", lang="hinglish",
                         include_general=True)
    devanagari = answer_local("गुरुत्वाकर्षण क्या है?", lang="hi",
                              include_general=True)
    assert "Gravity" in english["answer"]
    assert "Gravity" in roman["answer"]
    assert "गुरुत्वाकर्षण" in devanagari["answer"]


def test_unknown_general_question_declines_instead_of_inventing():
    assert answer_local(
        "Who won a local school contest yesterday?",
        include_general=True) is None


def test_all_external_adapters_remain_off_with_keys_present(monkeypatch):
    import ai_brain
    import ai_stream
    import gemini_vision
    import gemini_fallback
    import groq_fallback
    import openrouter_fallback

    for key in (
        "GANITRA_GEMINI_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY",
        "GANITRA_GROQ_API_KEY", "GROQ_API_KEY",
        "GANITRA_OPENROUTER_API_KEY", "OPENROUTER_API_KEY",
    ):
        monkeypatch.setenv(key, "configured-but-must-not-be-used")

    calls = []
    def forbidden(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("external HTTP transport must never run")
    # Patch each adapter's transport seam directly. This remains
    # dependency-free (requests is not required by Ganitra) and fails
    # if any provider path attempts an outbound request.
    for module in (gemini_fallback, groq_fallback,
                   openrouter_fallback, gemini_vision):
        for attr in ("_post_json", "_post_sse"):
            if hasattr(module, attr):
                monkeypatch.setattr(module, attr, forbidden)

    assert gemini_fallback.try_gemini_answer("Explain gravity") is None
    assert groq_fallback.try_groq_answer("Explain gravity") is None
    assert openrouter_fallback.try_openrouter_answer("Explain gravity") is None
    with pytest.raises(gemini_vision.VisionUnavailable):
        gemini_vision.transcribe_detailed(b"fake image", "image/png")

    assert ai_brain.brain_answer("Explain gravity") is None
    stream = ai_stream.stream_ai_events("Explain gravity", False)
    with pytest.raises(StopIteration):
        next(stream)
    assert calls == []


def test_hinglish_quadratic_root_sum_context_followup():
    from context_ref import (build_context_response, make_turn,
                              parse_context_ref)
    question = "x^2 - 5x + 6 = 0 ke roots batao"
    turn = make_turn(question, {
        "type": "quadratic", "op": "quadratic",
        "answer": "x = 2, x = 3"})
    ref = parse_context_ref("ab in roots ka yog batao")
    assert ref == {"intent": "roots_sum", "topic": None,
                   "positional": None}
    built = build_context_response(
        "ab in roots ka yog batao", ref, [turn], lang="hinglish")
    assert built is not None
    assert built[0]["answer"] == "Roots ka yog = 5"


def test_hinglish_quadratic_root_product_context_followup():
    from context_ref import (build_context_response, make_turn,
                              parse_context_ref)
    question = "x^2 - 5x + 6 = 0 ke roots batao"
    turn = make_turn(question, {
        "type": "quadratic", "op": "quadratic",
        "answer": "x = 2, x = 3"})
    ref = parse_context_ref("aur gunanphal?")
    assert ref == {"intent": "roots_product", "topic": None,
                   "positional": None}
    built = build_context_response(
        "aur gunanphal?", ref, [turn], lang="hinglish")
    assert built is not None
    assert built[0]["answer"] == "Roots ka gunanphal = 6"


def test_context_followups_resolve_after_hinglish_quadratic_question():
    from context_ref import build_context_response, make_turn, parse_context_ref
    turn = make_turn("x^2 - 5x + 6 = 0 ke roots batao", {
        "type": "quadratic", "op": "quadratic",
        "answer": "x = 2, x = 3"})
    for message, expected in (
        ("ab in roots ka yog batao", "Roots ka yog = 5"),
        ("aur gunanphal?", "Roots ka gunanphal = 6"),
    ):
        ref = parse_context_ref(message)
        result, _advice = build_context_response(
            message, ref, [turn], lang="hinglish")
        assert result["answer"] == expected



