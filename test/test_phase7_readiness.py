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
