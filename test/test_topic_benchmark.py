"""Cross-topic evaluation corpus and scoring regressions."""
from topic_benchmark import TOPIC_CASES, run_topic_benchmark


def test_topic_corpus_covers_classes_3_to_12_and_multiple_languages():
    assert {row[0] for row in TOPIC_CASES} == set(range(3, 13))
    assert {"en", "hi", "hinglish"} <= {row[1] for row in TOPIC_CASES}
    assert len({row[2] for row in TOPIC_CASES}) >= 12


def test_topic_benchmark_counts_missing_answers_as_failures():
    report = run_topic_benchmark(lambda _question: None)
    assert report["cases"] == len(TOPIC_CASES)
    assert report["passed"] == 0
    assert report["accuracy"] == 0
    assert all(not row["passed"] for row in report["details"])


def test_topic_benchmark_accepts_correct_numeric_answers_and_reports_slices():
    report = run_topic_benchmark(
        lambda _question: {"answer": "15", "steps": ["7 + 8 = 15"]}
    )
    # Only one case has this exact expected answer.
    assert report["cases"] == len(TOPIC_CASES)
    assert report["topic_scores"]["arithmetic"]["cases"] == 4
    assert report["class_scores"]["12"]["cases"] == 4
    assert report["language_scores"]["en"]["cases"] > 0

def test_real_solver_meets_cross_topic_baseline():
    report = run_topic_benchmark()
    failures = [
        f"Class {row['class']} {row['topic']} [{row['language']}]: "
        f"{row['question']} -> {row['answer']!r}; expected "
        f"{row['expected']!r}, extracted {row['actual']!r}"
        for row in report["details"] if not row["passed"]
    ]
    assert report["cases"] == len(TOPIC_CASES)
    assert report["passed"] >= 16, "\\n".join(failures)
