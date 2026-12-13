"""Phase 2 acceptance: class-wise maths, independent checks and repair."""
import aiverify
from ai_benchmark import CASES, _generated_cases
from stepcheck import step_check_result
from solver.methods import _answer_check


def test_class_3_to_12_benchmark_covers_all_classes_and_languages():
    corpus = list(CASES) + list(_generated_cases())
    assert len(corpus) == 1018
    assert {row[0] for row in corpus} == set(range(3, 13))
    assert {"en", "hi", "hinglish"} <= {row[1] for row in corpus}
    assert {row[2] for row in corpus} >= {"easy", "medium", "hard"}


def test_phase2_independent_verifier_checks_calculus_and_word_problem():
    derivative = {
        "answer": "Answer: 6*x",
        "steps": ["d2/dx2 (x^3) = 6*x"],
    }
    assert aiverify.deterministic_check(
        "Find the second derivative of x^3", derivative
    ) == ("pass", "derivative")

    integral = {
        "answer": "Answer: 1/3",
        "steps": ["Integral = 1/3"],
    }
    assert aiverify.deterministic_check(
        "Find the definite integral of x^2 from 0 to 1", integral
    ) == ("pass", "integral")

    good_word_problem = {
        "answer": "16 and 11",
        "steps": ["16 + 11 = 27", "16 - 11 = 5"],
    }
    assert aiverify.deterministic_check(
        "Find two numbers whose sum is 27 and whose difference is 5",
        good_word_problem,
    ) == ("pass", "two_numbers")


def test_phase2_wrong_student_work_gets_first_error_and_correct_step():
    out = step_check_result(
        "Solve 2x + 3 = 11\nmy solution:\n"
        "2x + 3 = 12\n2x = 9\nx = 4.5"
    )
    assert out is not None
    joined = " ".join(out.get("steps") or [])
    assert "very first step" in joined
    assert '"2x + 3 = 12"' in joined
    assert "2·x + 3 = 11" in joined
    assert out.get("answer") == "x = 4"


def test_phase2_unverified_or_wrong_ai_work_is_never_trusted(monkeypatch):
    monkeypatch.delenv("GANITRA_AIVERIFY", raising=False)
    bad = {"answer": "Answer: 5", "steps": ["2 + 2 = 5"]}
    assert aiverify.deterministic_check(
        "What is 2 + 2?", bad
    )[0] == "fail"
    assert aiverify.verify_chain(
        "What is 2 + 2?",
        [("provider", lambda: bad)],
    ) is None


def test_phase2_alternate_method_must_match_primary_answer_exactly():
    assert not _answer_check("2", "12")
    assert _answer_check("0.5", "1/2")
