"""Cross-domain, class-wise deterministic evaluation for Ganitra.

This complements the large arithmetic corpus in ai_benchmark.py.  The
cases here deliberately cover distinct school-maths topics and language
styles so a high arithmetic score cannot hide weak topic coverage.
"""
from __future__ import annotations

from collections import defaultdict
from typing import Callable, Any

# (class, language, topic, question, expected numeric values)
TOPIC_CASES = [
    (3, "en", "arithmetic", "What is 7 + 8?", [15]),
    (3, "hinglish", "arithmetic", "9 aur 6 kitne hote hain?", [15]),
    (4, "en", "arithmetic", "What is 12 multiplied by 4?", [48]),
    (4, "hi", "arithmetic", "84 को 7 से भाग दीजिए", [12]),
    (5, "en", "fractions", "Find 1/2 + 1/4", [0.75]),
    (5, "hinglish", "fractions", "3/4 me se 1/2 ghatao", [0.25]),
    (6, "en", "number_theory", "Find HCF of 12 and 18", [6]),
    (6, "hinglish", "number_theory", "LCM nikalo 4 aur 6 ka", [12]),
    (7, "en", "percentages", "What is 15% of 240?", [36]),
    (7, "en", "commercial_arithmetic",
     "Simple interest on Rs 1000 at 5% per year for 2 years?", [100]),
    (8, "en", "algebra", "Solve 2x + 3 = 11", [4]),
    (8, "hinglish", "algebra", "3x - 5 = 10, x kitna hai?", [5]),
    (9, "en", "probability",
     "A coin is tossed once. Probability of getting a head?", [0.5]),
    (9, "en", "statistics", "Find the mean of 2, 4 and 6", [4]),
    (10, "en", "geometry", "Find the area of a triangle with base 10 cm and height 6 cm", [30]),
    (10, "en", "geometry",
     "A circle has radius 7 cm. Find its circumference. Use pi = 22/7.", [44]),
    (10, "en", "quadratics", "Solve x^2 - 5x + 6 = 0", [2, 3]),
    (11, "en", "trigonometry", "Find sin 30 degrees", [0.5]),
    (11, "en", "sequences", "Find the 8th term of AP 3, 5, 7, ...", [17]),
    (11, "en", "statistics", "Find the median of 2, 4, 6, 8, 10", [6]),
    (12, "en", "calculus", "Differentiate x^3 with respect to x", []),
    (12, "en", "calculus", "Find the definite integral of x^2 from 0 to 1", []),
    (12, "en", "matrices", "Find the determinant of [[1, 2], [3, 4]]", [-2]),
    (12, "en", "vectors", "Find the magnitude of vector (3, 4)", [5]),
]


def _answer_text(result: Any) -> str:
    if isinstance(result, dict):
        return str(result.get("answer") or "")
    return str(result or "")


def _numeric_values(result: Any, question: str) -> list[float]:
    try:
        from aiverify import extract_claim
        claim = extract_claim(_answer_text(result), question)
        return [float(value) for value in (claim or {}).get("values") or []]
    except Exception:
        return []


def run_topic_benchmark(answer_fn: Callable[[str], Any] | None = None) -> dict:
    """Run the fixed topic corpus and return auditable per-case results."""
    if answer_fn is None:
        from solver.router import solve_question
        answer_fn = solve_question

    by_topic = defaultdict(lambda: {"cases": 0, "passed": 0})
    by_class = defaultdict(lambda: {"cases": 0, "passed": 0})
    by_language = defaultdict(lambda: {"cases": 0, "passed": 0})
    details = []
    for student_class, language, topic, question, expected in TOPIC_CASES:
        try:
            result = answer_fn(question)
        except Exception as exc:
            result = None
            error = type(exc).__name__
        else:
            error = None
        answer = _answer_text(result)
        actual = _numeric_values(result, question)
        if expected:
            passed = (len(actual) == len(expected) and
                      all(abs(a - b) <= max(1e-8, abs(b) * 1e-8)
                          for a, b in zip(sorted(actual), sorted(expected))))
        else:
            # Expression-valued calculus outputs are evaluated by the
            # independent symbolic verifier, not numeric token extraction.
            try:
                from aiverify import deterministic_check
                passed = bool(answer) and deterministic_check(
                    question, result if isinstance(result, dict)
                    else {"answer": answer})[0] == "pass"
            except Exception:
                passed = False

        for bucket, key in ((by_topic, topic), (by_class, str(student_class)),
                            (by_language, language)):
            bucket[key]["cases"] += 1
            bucket[key]["passed"] += int(passed)
        details.append({
            "class": student_class, "language": language, "topic": topic,
            "question": question, "expected": expected, "actual": actual,
            "answer": answer[:500], "passed": passed, "error": error,
        })

    total = len(details)
    passed = sum(row["passed"] for row in details)
    return {
        "cases": total, "passed": passed,
        "accuracy": passed / total if total else 0.0,
        "topic_scores": dict(by_topic), "class_scores": dict(by_class),
        "language_scores": dict(by_language), "details": details,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_topic_benchmark(), ensure_ascii=False, indent=2))
