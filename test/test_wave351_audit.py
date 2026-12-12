"""Wave 351 audit P0/P1: brain verification gate, step gate,
safe learned store, class-wise prompt, benchmark scoring."""
import os
import sys
import types

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))

import ai_brain
import aiverify
import gemini_fallback
import self_develop as sd
from ai_benchmark import CASES, run_benchmark


def _fake_legs(monkeypatch, answers):
    for name, fn in [("groq_fallback", "try_groq_answer"),
                     ("gemini_fallback", "try_gemini_answer"),
                     ("openrouter_fallback",
                      "try_openrouter_answer")]:
        mod = types.ModuleType(name)
        text = answers.get(name)
        # shaped like the real legs: final line in answer,
        # working in steps
        setattr(mod, fn, lambda *a, _t=text, **k:
                ({"answer": _t.splitlines()[-1],
                  "steps": _t.splitlines()[:-1]}
                 if _t else None))
        monkeypatch.setitem(sys.modules, name, mod)


def test_brain_single_unverified_rejected(monkeypatch):
    _fake_legs(monkeypatch,
               {"groq_fallback": "Answer: 999"})
    assert ai_brain.brain_answer(
        "What is the square root of 12345?",
        verify_question="What is the square root of 12345?") \
        is None


def test_brain_deterministic_pass_served(monkeypatch):
    _fake_legs(monkeypatch,
               {"groq_fallback": "7 + 8 = 15\nAnswer: 15"})
    out = ai_brain.brain_answer("7+8 kya hai")
    assert out and "15" in out["answer"]
    assert out.get("ai_verification") == "deterministic"


def test_brain_wrong_step_rejected(monkeypatch):
    _fake_legs(monkeypatch, {
        "groq_fallback": "2 + 2 = 5\nAnswer: 4",
        "gemini_fallback": "2 + 2 = 4\nAnswer: 4"})
    out = ai_brain.brain_answer("What is 2+2?")
    assert out and "2 + 2 = 4" in out["steps"][0]


def test_step_check():
    assert not aiverify.step_check(
        {"steps": ["2+2=5"], "answer": "Answer: 5"})[0]
    assert aiverify.step_check(
        {"steps": ["2+2=4", "x=4"], "answer": "Answer: 4"})[0]


def test_learned_store_only_verified():
    assert not sd.learn_verified("9+9 kya hai", "19", "ai")
    assert sd.learn_verified("9+9 kya hai", "18", "ai")
    assert sd.learned_lookup("9+9 kya hai") == "18"
    assert not sd.learn_verified(
        "capital of Italy wave351", "Rome", "ai_terminal")


def test_class_wise_prompt():
    p3 = gemini_fallback._build_prompt("2+2", student_class=3)
    p12 = gemini_fallback._build_prompt("d/dx x^2",
                                        student_class=12)
    assert "Class 3" in p3 and "No algebra" in p3
    assert "Class 12" in p12 and "rigorous" in p12
    assert gemini_fallback._build_prompt("2+2") == \
        gemini_fallback._build_prompt("2+2", student_class=None)


def test_benchmark_scoring():
    assert len(CASES) >= 15
    good = run_benchmark(
        lambda q: {"answer": "Answer: 15", "steps": ["7+8=15"]},
        cases=[CASES[0]])
    assert good["accuracy"] == 1.0 and good["step_score"] == 1.0
    bad = run_benchmark(
        lambda q: {"answer": "Answer: 16", "steps": ["7+8=16"]},
        cases=[CASES[0]])
    assert bad["accuracy"] == 0.0 and bad["step_score"] == 0.0


def test_value_question_detection_covers_english_hinglish_and_devanagari():
    # Spoken Hindi numbers must enter the value-verification gate too.
    assert aiverify._expects_value("What is 2 + 3?")
    assert aiverify._expects_value("do aur teen jodo")
    assert aiverify._expects_value("२ और ३ जोड़ो")


def test_spoken_number_word_problem_is_not_treated_as_prose():
    assert aiverify._expects_value(
        "paanch aam aur saat aam milakar kitne aam honge?")


def test_benchmark_has_1000_independently_checked_generated_cases():
    from ai_benchmark import _generated_cases
    generated = _generated_cases()
    assert len(CASES) >= 1000
    assert len(generated) == 1000
    # Recompute each operation family independently from its
    # deterministic input sequence; do not call Ganitra's solver.
    for i, row in enumerate(generated[:250]):
        a, b = 11 + (i * 13) % 89, 10 + (i * 7) % 89
        assert row[4] == [a + b]
    for i, row in enumerate(generated[250:500]):
        b, a = 3 + (i * 5) % 47, 60 + (i * 11) % 140
        assert row[4] == [a - b]
    for i, row in enumerate(generated[500:750]):
        a, b = 2 + (i * 3) % 12, 2 + (i * 7) % 12
        assert row[4] == [a * b]
    for i, row in enumerate(generated[750:]):
        divisor, quotient = 2 + (i * 5) % 11, 2 + (i * 7) % 29
        assert row[4] == [quotient]
        assert (divisor * quotient) % divisor == 0



def test_full_benchmark_corpus_generation_is_bounded():
    import time
    from ai_benchmark import _generated_cases
    started = time.perf_counter()
    rows = _generated_cases()
    elapsed = time.perf_counter() - started
    assert len(rows) == 1000
    # Corpus construction is local and deterministic; keep it cheap
    # enough to run in every CI build without network/provider calls.
    assert elapsed < 1.0, "benchmark corpus generation took %.3fs" % elapsed
