"""Unified AI regression tests.

These tests pin the general-assistant routing boundary: real non-maths
questions use the configured AI brain, while provider failure keeps the
existing honest local fallback. No live provider/network is required.
"""
import ai_brain
import fallback


def test_nonmaths_question_uses_general_ai_mode(monkeypatch):
    seen = {}

    def fake_brain(question, **kwargs):
        seen["question"] = question
        seen.update(kwargs)
        return {
            "type": "Ganitra",
            "answer": "Photosynthesis is how green plants make food.",
            "steps": [],
            "ai_verification": "prose",
        }

    monkeypatch.setattr(ai_brain, "brain_answer", fake_brain)
    result = fallback._with_fallback_chain(
        "Explain photosynthesis in simple words.", {},
        lang="en", student_class="7",
        history=[{"question": "What is a plant?", "answer": "A living thing."}],
    )

    assert result["fallback_kind"] == "general_ai"
    assert result["op"] == "general_ai"
    assert "Photosynthesis" in result["answer"]
    assert seen["mode"] == "general"
    assert seen["student_class"] == "7"
    assert seen["history"][0]["question"] == "What is a plant?"


def test_personal_everyday_question_uses_general_ai_mode(monkeypatch):
    calls = []

    def fake_brain(question, **kwargs):
        calls.append((question, kwargs))
        return {"answer": "You could start with a calm, honest apology.",
                "steps": []}

    monkeypatch.setattr(ai_brain, "brain_answer", fake_brain)
    result = fallback._with_fallback_chain(
        "How can I apologise to my friend after an argument?", {},
        lang="en")

    assert result["fallback_kind"] == "general_ai"
    assert "apology" in result["answer"]
    assert calls and calls[0][1]["mode"] == "general"


def test_general_ai_provider_miss_keeps_honest_fallback(monkeypatch):
    monkeypatch.setattr(ai_brain, "brain_answer",
                        lambda *args, **kwargs: None)
    result = fallback._with_fallback_chain(
        "Explain photosynthesis.", {}, lang="en")

    assert result["fallback_kind"] == "nonmaths"
    assert result.get("plain") is True
    assert "only solves Maths" in result["answer"]


def test_math_question_does_not_enter_general_ai_route(monkeypatch):
    calls = []
    monkeypatch.setattr(
        ai_brain, "brain_answer",
        lambda *args, **kwargs: calls.append(kwargs) or None)

    # The non-maths routing gate must not divert a mathematical problem.
    assert fallback._is_nonmaths("What is 25% of 400?") is False
    assert calls == []
