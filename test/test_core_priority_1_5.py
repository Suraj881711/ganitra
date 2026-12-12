"""Focused regression tests for Ganitra core priorities 1–5."""
import aiverify
from solver.router import normalize_hinglish


def test_mixed_hinglish_question_is_canonicalised():
    assert normalize_hinglish(
        "240 ka 15 pratishat kitna hai"
    ).strip() == "15% of 240"


def test_numeric_step_equations_are_checked():
    ok, reason = aiverify.step_check({
        "steps": ["2 + 2 = 5"],
        "answer": "Answer: 4",
    })
    assert not ok
    assert reason == "step_unbalanced"


def test_verifier_disabled_fails_closed(monkeypatch):
    monkeypatch.setenv("GANITRA_AIVERIFY", "0")
    called = []
    out = aiverify.verify_chain(
        "Find the HCF of 144 and 180",
        [("provider", lambda: called.append(True) or {
            "answer": "Answer: 36", "steps": ["HCF = 36"]})],
    )
    assert out is None
    assert called == []


def test_value_answer_without_working_is_rejected(monkeypatch):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    out = aiverify.verify_chain(
        "Find the HCF of 144 and 180",
        [("provider", lambda: {
            "answer": "Answer: 36", "steps": []})],
    )
    assert out is None


def test_deterministically_verified_answer_with_working_passes(monkeypatch):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    out = aiverify.verify_chain(
        "Find the HCF of 144 and 180",
        [("provider", lambda: {
            "answer": "Answer: 36", "steps": ["HCF(144, 180) = 36"]})],
    )
    assert out is not None
    assert out.get("ai_verification") == "deterministic"


def test_step_verifier_exception_fails_closed(monkeypatch):
    def broken_parser(_text):
        raise RuntimeError("simulated parser failure")

    monkeypatch.setattr(aiverify, "_numeric_side", broken_parser)
    ok, reason = aiverify.step_check({
        "steps": ["2 + 2 = 4"],
        "answer": "Answer: 4",
    })
    assert not ok
    assert reason == "step_check_error"


def test_verifier_understands_spelled_out_simple_interest_data():
    question = (
        "Find the simple interest on rupees five thousand "
        "at six percent per annum for three years"
    )
    result = {
        "answer": "Answer: 900",
        "steps": [
            "SI = (P × R × T) / 100",
            "SI = (5000 × 6 × 3) / 100 = 900",
        ],
    }
    assert aiverify.deterministic_check(question, result) == (
        "pass", "simple_interest"
    )
