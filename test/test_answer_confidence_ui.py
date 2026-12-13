"""Regression contract for student-visible answer verification states."""
from pathlib import Path

from notation import annotate_result


def test_response_annotation_preserves_verification_metadata():
    result = {
        "answer": "42",
        "ai_verification": "unverified_consensus",
        "ai_verified": False,
        "ai_confidence": "low",
    }
    annotated = annotate_result(dict(result))
    assert annotated["ai_verification"] == "unverified_consensus"
    assert annotated["ai_verified"] is False
    assert annotated["ai_confidence"] == "low"


def test_chat_displays_deterministic_and_unverified_states_distinctly():
    template = (Path(__file__).resolve().parents[1]
                / "templates" / "index.html").read_text(encoding="utf-8")

    assert 'result.ai_verification === "deterministic"' in template
    assert "result.ai_verified === true" in template
    assert 'result.ai_verification === "unverified_consensus"' in template
    assert "result.ai_verified === false" in template
    assert "Verified by calculation" in template
    assert "not been independently verified" in template
    assert "independently maths se verify nahi hua" in template
