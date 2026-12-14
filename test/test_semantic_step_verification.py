"""Independent semantic verification of AI-generated working steps."""

import aiverify


def test_semantic_checker_rejects_wrong_intermediate_algebra_step():
    verdict, reason = aiverify.semantic_step_check(
        "Solve 2x + 3 = 11",
        {
            # The final claim is intentionally right, but the written
            # working contains an invalid sign move.
            "steps": ["2x = 11 + 3", "x = 7"],
            "answer": "x = 4",
        },
    )
    assert verdict == "fail"
    assert reason == "semantic_step_invalid"


def test_semantic_checker_accepts_valid_equivalent_working():
    verdict, reason = aiverify.semantic_step_check(
        "Solve 2x + 3 = 11",
        {
            "steps": ["2x + 3 = 11", "2x = 8", "x = 4"],
            "answer": "x = 4",
        },
    )
    assert verdict == "pass"
    assert reason == "semantic_steps"


def test_semantic_checker_is_explicit_when_question_family_is_out_of_scope():
    verdict, reason = aiverify.semantic_step_check(
        "Who was Euler?",
        {
            "steps": ["Euler was a mathematician."],
            "answer": "Leonhard Euler was a mathematician.",
        },
    )
    assert verdict == "not_applicable"
    assert reason == "semantic_steps_out_of_scope"


def test_semantic_checker_fails_closed_when_checker_raises(monkeypatch):
    import stepcheck

    def broken(*args, **kwargs):
        raise RuntimeError("simulated semantic checker failure")

    monkeypatch.setattr(stepcheck, "step_check_result", broken)
    verdict, reason = aiverify.semantic_step_check(
        "Solve 2x + 3 = 11",
        {"steps": ["2x = 8", "x = 4"], "answer": "x = 4"},
    )
    assert verdict == "fail"
    assert reason == "semantic_step_check_error"


def test_verify_chain_rejects_invalid_steps_even_if_final_answer_is_right(monkeypatch):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    result = aiverify.verify_chain(
        "Solve 2x + 3 = 11",
        [("provider", lambda: {
            "steps": ["2x = 11 + 3", "x = 7"],
            "answer": "x = 4",
        })],
    )
    assert result is None


def test_semantic_checker_does_not_apply_algebra_parser_to_word_problems():
    verdict, reason = aiverify.semantic_step_check(
        "What is the simple interest on Rs 5000 at 6% per annum for 3 years?",
        {
            "steps": [
                "SI = (P × R × T) / 100",
                "SI = (5000 × 6 × 3) / 100 = 900",
            ],
            "answer": "900",
        },
    )
    assert verdict == "not_applicable"
    assert reason == "semantic_steps_out_of_scope"


def test_semantic_checker_does_not_reject_prose_answers_without_steps():
    verdict, reason = aiverify.semantic_step_check(
        "Riemann kaun the?",
        {"steps": [], "answer": "Bernhard Riemann was a mathematician."},
    )
    assert verdict == "not_applicable"
    assert reason == "semantic_steps_out_of_scope"
