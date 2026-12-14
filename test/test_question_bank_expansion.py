"""Independent quality gates for the versioned question-bank expansion."""
import difflib
import json
import os
import re
from collections import Counter

import sympy as sp

import bank

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "bank_data.jsonl")
EXPANSION = os.path.join(ROOT, "bank_expansion_v1.jsonl")


def _records(path):
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _norm(value):
    import unicodedata
    value = unicodedata.normalize("NFC", str(value or "")).translate(
        str.maketrans("०१२३४५६७८९", "0123456789")).lower()
    value = "".join(" " if unicodedata.category(ch)[0] in ("P", "S") else ch
                    for ch in value)
    return re.sub(r"\s+", " ", value).strip()


def test_expansion_has_at_least_five_items_for_every_existing_class_topic():
    original = _records(BASE)
    added = _records(EXPANSION)
    expected = {(int(item["class"]), item["topic"]) for item in original}
    actual = Counter((int(item["class"]), item["topic"]) for item in added)
    assert len(expected) == 87
    assert set(actual) == expected
    assert all(actual[pair] >= (10 if pair[0] in (11, 12) else 5) for pair in expected)
    assert len(added) >= 495


def test_expansion_schema_metadata_and_independent_sympy_recomputation():
    required = {"id", "class", "topic", "kind", "language", "question",
                "steps", "final_answer", "givens", "answer_value",
                "verify_method", "verified_at"}
    added = _records(EXPANSION)
    assert len({item["id"] for item in added}) == len(added)
    for item in added:
        assert required <= item.keys()
        assert isinstance(item["class"], int) and 6 <= item["class"] <= 12
        assert isinstance(item["topic"], str) and item["topic"].strip()
        assert isinstance(item["question"], str) and len(item["question"]) > 35
        assert isinstance(item["steps"], list) and len(item["steps"]) >= 3
        assert all(isinstance(step, str) and step.strip() for step in item["steps"])
        assert isinstance(item["givens"], dict) and "expression" in item["givens"]
        assert item["verify_method"] == "sympy-recompute:arithmetic"
        assert item["verified_at"] == "20261214"
        calculated = sp.sympify(item["givens"]["expression"])
        recorded = sp.sympify(item["answer_value"])
        assert abs(float(sp.N(calculated - recorded))) < 1e-7, item["id"]
        assert item["answer_value"] in item["final_answer"]
        assert item["givens"]["expression"] in " ".join(item["steps"])


def test_exact_normalized_duplicates_against_entire_legacy_bank_and_batch():
    original = _records(BASE)
    added = _records(EXPANSION)
    legacy = {_norm(item["question"]) for item in original}
    new = [_norm(item["question"]) for item in added]
    assert len(new) == len(set(new)), "duplicate inside expansion"
    assert not (legacy & set(new)), "expansion collides with legacy bank"


def test_near_duplicate_guard_for_new_items_and_same_topic_legacy_items():
    original = _records(BASE)
    added = _records(EXPANSION)
    # Compare new items pairwise and against legacy items in the same
    # class/topic. The 0.94 threshold catches copy-with-number-changes
    # while allowing genuinely different problem statements.
    new_questions = {item["question"] for item in added}
    groups = {}
    for item in original + added:
        groups.setdefault((int(item["class"]), item["topic"]), []).append(item["question"])
    for key, questions in groups.items():
        for i, left in enumerate(questions):
            for right in questions[i + 1:]:
                ratio = difflib.SequenceMatcher(None, _norm(left), _norm(right)).ratio()
                # Historical bank contains some near-duplicate pairs; only
                # enforce this gate whenever at least one side is new.
                if left in new_questions or right in new_questions:
                    assert ratio < 0.94, (key, ratio, left, right)


def test_real_class_aware_lookup_loads_versioned_expansion():
    added = _records(EXPANSION)
    for item in added:
        found = bank.lookup(item["question"], student_class=item["class"])
        assert found is not None
        assert found["id"] == item["id"]
        result = bank.lookup_result(item["question"], student_class=item["class"])
        assert result["verified"] is True
        assert result["bank_id"] == item["id"]
        assert result["answer"] == item["final_answer"]
    all_questions = [_norm(item["question"]) for item in _records(BASE) + added]
    assert bank.bank_size() == len(set(all_questions))

def test_topic_specific_hcf_triangle_and_simultaneous_equation_rules():
    import math

    x, y = sp.symbols("x y")
    for item in _records(EXPANSION):
        topic = item["topic"].lower()
        if topic == "hcf and lcm":
            first = item["givens"]["first_number"]
            second = item["givens"]["second_number"]
            common = item["givens"]["hcf"]
            assert common == math.gcd(first, second)
            assert int(item["answer_value"]) == first * second // common
        elif topic == "triangles":
            first = item["givens"]["first_angle_degrees"]
            second = item["givens"]["second_angle_degrees"]
            third = int(item["answer_value"])
            assert 0 < first < 180 and 0 < second < 180 and 0 < third < 180
            assert first + second + third == 180
        elif topic in ("pair of linear equations",
                       "linear equations in two variables"):
            first_lhs, first_rhs = item["givens"]["first_equation"].split("=")
            second_lhs, second_rhs = item["givens"]["second_equation"].split("=")
            # Normalize Unicode minus and explicit implicit multiplication (2x/3y).
            first_lhs = re.sub(r"(?<=\d)(?=[xy])", "*", first_lhs.replace("−", "-"))
            second_lhs = re.sub(r"(?<=\d)(?=[xy])", "*", second_lhs.replace("−", "-"))
            solved = sp.solve((sp.Eq(sp.sympify(first_lhs), sp.sympify(first_rhs)),
                               sp.Eq(sp.sympify(second_lhs), sp.sympify(second_rhs))), (x, y))
            assert solved[x] == sp.Integer(item["answer_value"])


def test_topic_formula_metadata_independently_recomputes_senior_and_cube_items():
    for item in _records(EXPANSION):
        givens = item["givens"]
        topic = item["topic"].lower()
        if topic == "compound interest" and "principal" in givens:
            p = sp.Integer(givens["principal"])
            rate = sp.Rational(str(givens["rate_percent"]))
            years = int(givens["years"])
            expected = p * (1 + rate / 100) ** years - p
            assert abs(float(sp.N(expected - sp.sympify(item["answer_value"])))) < 1e-7, item["id"]
        elif topic == "quadratic equations" and {"a", "b", "c"} <= givens.keys():
            expected = sp.Integer(givens["b"])**2 - 4*sp.Integer(givens["a"])*sp.Integer(givens["c"])
            assert abs(float(sp.N(expected - sp.sympify(item["answer_value"])))) < 1e-7, item["id"]
        elif topic == "mensuration" and givens.get("shape") == "cube":
            expected = sp.Integer(givens["edge_cm"])**3
            assert abs(float(sp.N(expected - sp.sympify(item["answer_value"])))) < 1e-7, item["id"]
        elif topic == "mensuration" and givens.get("shape") in ("rectangle", "square", "cuboid"):
            dimensions = [sp.Integer(value) for value in re.findall(r"\\d+", givens["measure"])]
            shape, measure = givens["shape"], givens["measure"].lower()
            if shape == "rectangle" and "×" in givens["measure"]:
                expected = dimensions[0] * dimensions[1]
            elif shape == "rectangle" and " and " in measure:
                expected = 2 * (dimensions[0] + dimensions[1])
            elif shape == "square":
                expected = dimensions[0]**2
            elif shape == "cuboid":
                expected = dimensions[0] * dimensions[1] * dimensions[2]
            else:
                raise AssertionError(f"Unsupported planar/box mensuration metadata: {item['id']}")
            assert abs(float(sp.N(expected - sp.sympify(item["answer_value"])))) < 1e-7, item["id"]
        elif topic == "mensuration" and "radius_cm" in givens:
            r = sp.Integer(givens["radius_cm"])
            h = sp.Integer(givens.get("height_cm", 0))
            shape, measure = givens["shape"], givens["measure"].lower()
            if shape == "cylinder" and "volume" in measure:
                expected = sp.Rational(22, 7) * r**2 * h
            elif shape == "cylinder" and "curved surface area" in measure:
                expected = 2 * sp.Rational(22, 7) * r * h
            elif shape == "sphere" and "surface area" in measure:
                expected = 4 * sp.Rational(22, 7) * r**2
            elif shape == "cone" and "volume" in measure:
                expected = sp.Rational(1, 3) * sp.Rational(22, 7) * r**2 * h
            elif shape == "hemisphere" and "curved surface area" in measure:
                expected = 2 * sp.Rational(22, 7) * r**2
            else:
                raise AssertionError(f"Unsupported mensuration formula: {item['id']}")
            assert abs(float(sp.N(expected - sp.sympify(item["answer_value"])))) < 1e-7, item["id"]
