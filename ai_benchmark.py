"""Wave 351 (audit P1): Ganitra AI benchmark.

Class-wise (3-12), Hindi/English/Hinglish, easy-hard cases with
known answers. run_benchmark(answer_fn) scores final-answer
accuracy AND step balance — mocked legs in tests, live legs
only when run manually (`python3 ai_benchmark.py --live`),
never in CI. This measures the AI legs; the deterministic
solver has its own suite."""
from __future__ import annotations

CASES = [
    # (class, lang, difficulty, question, expected values)
    (3, "en", "easy", "What is 7 + 8?", [15]),
    (3, "hinglish", "easy", "9 aur 6 kitne hote hain?", [15]),
    (4, "en", "easy", "What is 12 x 4?", [48]),
    (5, "hi", "easy", "240 ka aadha kitna hota hai?", [120]),
    (6, "en", "easy", "Find HCF of 12 and 18", [6]),
    (6, "hinglish", "medium", "LCM nikalo 4 aur 6 ka", [12]),
    (7, "en", "medium", "What is 15% of 240?", [36]),
    (7, "en", "medium",
     "Simple interest on Rs 1000 at 5% per year for 2 years?",
     [100]),
    (8, "en", "medium", "Solve 2x + 3 = 11", [4]),
    (8, "hinglish", "medium", "3x - 5 = 10, x kitna hai?", [5]),
    (9, "en", "medium",
     "A coin is tossed once. Probability of getting a head?",
     [0.5]),
    (10, "en", "medium",
     "A circle has radius 7 cm. Find its circumference. "
     "Use pi = 22/7.", [44]),
    (10, "en", "hard", "Solve x^2 - 5x + 6 = 0", [2, 3]),
    (10, "hi", "medium", "12 aur 16 ka HCF nikalo", [4]),
    (11, "en", "hard", "Differentiate x^3 with respect to x",
     []),  # expression answer: step score only
    (12, "en", "hard", "Integrate 2x dx", []),
    (12, "en", "hard",
     "What is the value of 15 + 25 x 4?", [115]),
    (6, "en", "hard",
     "Two numbers are in ratio 3:5 and their sum is 40. "
     "Find the numbers.", [15, 25]),
]


def _generated_cases():
    """1,000 deterministic arithmetic cases with independently
    computed integer answers (not produced by Ganitra). The corpus
    spans four operation families, five school classes and three
    language styles; every division is exact."""
    rows = []
    styles = ("en", "hinglish", "hi")
    for i in range(250):
        cls = 3 + (i % 6)
        lang = styles[i % len(styles)]
        a, b = 11 + (i * 13) % 89, 10 + (i * 7) % 89
        if lang == "en":
            q = f"What is {a} + {b}?"
        elif lang == "hinglish":
            q = f"{a} aur {b} jodo, kitna hoga?"
        else:
            q = f"{a} + {b} ka yog kya hai?"
        rows.append((cls, lang, "easy", q, [a + b]))

    for i in range(250):
        cls = 4 + (i % 6)
        lang = styles[(i + 1) % len(styles)]
        b, a = 3 + (i * 5) % 47, 60 + (i * 11) % 140
        if lang == "en":
            q = f"Subtract {b} from {a}. Find the difference."
        elif lang == "hinglish":
            q = f"{a} me se {b} ghatao."
        else:
            q = f"{a} - {b} ka antar batao."
        rows.append((cls, lang, "easy", q, [a - b]))

    for i in range(250):
        cls = 4 + (i % 7)
        lang = styles[(i + 2) % len(styles)]
        a, b = 2 + (i * 3) % 12, 2 + (i * 7) % 12
        if lang == "en":
            q = f"Calculate {a} multiplied by {b}."
        elif lang == "hinglish":
            q = f"{a} ko {b} se multiply karo."
        else:
            q = f"{a} guna {b} kitna hota hai?"
        rows.append((cls, lang, "medium", q, [a * b]))

    for i in range(250):
        cls = 5 + (i % 7)
        lang = styles[i % len(styles)]
        divisor, quotient = 2 + (i * 5) % 11, 2 + (i * 7) % 29
        dividend = divisor * quotient
        if lang == "en":
            q = f"Divide {dividend} by {divisor}. What is the quotient?"
        elif lang == "hinglish":
            q = f"{dividend} ko {divisor} se divide karo."
        else:
            q = f"{dividend} / {divisor} ka bhagfal batao."
        rows.append((cls, lang, "medium", q, [quotient]))
    return rows


# Generated gold answers are calculated with Python integer arithmetic,
# independently from the solver and AI answer pipeline.
CASES.extend(_generated_cases())


def _values_of(result, question):
    try:
        from aiverify import extract_claim
        text = result.get("answer") if isinstance(result, dict) \
            else str(result or "")
        claim = extract_claim(text, question)
        if not claim:
            return []
        return [float(v) for v in claim.get("values") or []]
    except Exception:
        return []


def run_benchmark(answer_fn, cases=None):
    """answer_fn(question) -> result dict/str/None.
    Returns accuracy + step-correctness report; never raises."""
    from aiverify import step_check
    rows, scored, correct, step_ok, answered = [], 0, 0, 0, 0
    for cls, lang, diff, q, expected in (cases or CASES):
        try:
            result = answer_fn(q)
        except Exception:
            result = None
        got = _values_of(result, q)
        if isinstance(result, dict):
            answered += bool(str(result.get("answer", "")).strip()) \
                and result.get("op") not in ("not_found", "unknown") \
                and result.get("fallback_kind") != "not_found"
        else:
            answered += bool(result)
        ok = None
        if expected:
            scored += 1
            ok = all(any(abs(g - e) <= max(1e-6, 1e-4 * abs(e))
                         for g in got) for e in expected)
            correct += bool(ok)
        sok = bool(result) and step_check(
            result if isinstance(result, dict)
            else {"answer": str(result)})[0]
        step_ok += bool(sok)
        rows.append({"class": cls, "lang": lang,
                     "difficulty": diff, "question": q,
                     "expected": expected, "got": got,
                     "correct": ok, "steps_ok": sok})
    n = len(rows) or 1
    by_class, by_language = {}, {}
    for row in rows:
        if row["correct"] is None:
            continue
        for buckets, key in ((by_class, str(row["class"])),
                             (by_language, row["lang"])):
            item = buckets.setdefault(key, {"scored": 0, "correct": 0})
            item["scored"] += 1
            item["correct"] += int(bool(row["correct"]))
    for buckets in (by_class, by_language):
        for item in buckets.values():
            item["accuracy"] = item["correct"] / item["scored"]
    return {"cases": len(rows), "scored": scored,
            "answered": answered,
            "coverage": answered / n,
            # Missing model responses count as incorrect in end-user
            # accuracy; coverage separately distinguishes outages/quota.
            "accuracy": (correct / scored) if scored else None,
            "step_score": step_ok / n,
            "by_class": by_class, "by_language": by_language,
            "rows": rows}


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description="Ganitra AI answer benchmark")
    parser.add_argument("--live", action="store_true",
                        help="call the configured live AI provider chain")
    parser.add_argument("--solver", action="store_true",
                        help="benchmark the real in-process Ganitra solve pipeline without provider calls")
    parser.add_argument("--json", default="",
                        help="optional path for a machine-readable report")
    parser.add_argument("--topics", action="store_true",
                        help="use the 24-case cross-topic Classes 3-12 corpus")
    args = parser.parse_args()
    if args.live and args.solver:
        parser.error("--live and --solver are mutually exclusive")
    if args.live or args.solver:
        if args.live:
            from ai_brain import brain_answer
            solve = lambda q: brain_answer(q, verify_question=q)
        else:
            from api import _solve_friendly
            solve = _solve_friendly
        if args.topics:
            from topic_benchmark import TOPIC_CASES
            benchmark_cases = TOPIC_CASES
        else:
            benchmark_cases = None
        report = run_benchmark(solve, cases=benchmark_cases)
        summary = {key: report[key] for key in (
            "cases", "scored", "answered", "coverage", "accuracy",
            "step_score", "by_class", "by_language")}
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        if args.json:
            Path(args.json).write_text(
                json.dumps(report, ensure_ascii=False, indent=2),
                encoding="utf-8")
        for row in report["rows"]:
            if row["correct"] is False or not row["steps_ok"]:
                print("FAIL", row)
    else:
        if args.topics:
            from topic_benchmark import TOPIC_CASES
            print(len(TOPIC_CASES), "cross-topic cases; use --solver or --live")
        else:
            print(len(CASES), "cases; run with --live for live legs")
