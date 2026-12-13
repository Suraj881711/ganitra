"""Phase 7 focused readiness/performance smoke checks."""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_benchmark import _generated_cases
from fallback import _is_nonmaths


def test_generated_benchmark_corpus_builds_within_smoke_budget():
    started = time.perf_counter()
    cases = _generated_cases()
    elapsed = time.perf_counter() - started
    assert len(cases) == 1000
    # This is a deterministic corpus-generation smoke budget, not
    # a claim about end-to-end production request latency.
    assert elapsed < 2.0


def test_named_maths_history_questions_are_not_rejected_as_nonmaths():
    assert not _is_nonmaths("Hilbert kaun the?")
    assert not _is_nonmaths("Riemann kaun the?")
    assert not _is_nonmaths("Who was David Hilbert?")



def test_generated_benchmark_balances_operation_and_language_groups():
    cases = _generated_cases()
    assert len(cases) == 1000
    styles = {"en", "hinglish", "hi"}
    groups = [cases[i:i + 250] for i in range(0, 1000, 250)]
    assert len(groups) == 4
    for group in groups:
        assert len(group) == 250
        assert {row[1] for row in group} == styles
        assert all(isinstance(row[0], int) and 3 <= row[0] <= 11
                   for row in group)
        assert all(isinstance(row[4], list) and len(row[4]) == 1
                   and isinstance(row[4][0], int) for row in group)


def test_benchmark_counts_missing_solver_answers_as_incorrect():
    from ai_benchmark import run_benchmark

    report = run_benchmark(
        lambda _question: None,
        cases=[(8, "hinglish", "easy", "8 aur 9 jodo", [17])],
    )
    assert report["cases"] == 1
    assert report["scored"] == 1
    assert report["answered"] == 0
    assert report["coverage"] == 0
    assert report["accuracy"] == 0
    assert report["step_score"] == 0
