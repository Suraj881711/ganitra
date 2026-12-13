"""Regression tests for incomplete and underdetermined maths prompts."""
from incomplete_q import check_incomplete


def test_single_requested_variable_with_two_unknowns_needs_more_data():
    out = check_incomplete("Find x from x + y = 5")
    assert out is not None
    assert out["missing"].startswith("multiple unknowns")
    assert "one equation" in out["ask_line"]


def test_hinglish_single_variable_ambiguity_needs_clarification():
    out = check_incomplete("x ki value batao, x + y = 5")
    assert out is not None
    assert "doosri equation" in out["ask_line"].lower()


def test_general_solution_request_is_not_misclassified():
    assert check_incomplete("Solve x + y = 5") is None


def test_second_equation_resolves_ambiguity():
    assert check_incomplete("Find x from x + y = 5, y = 2") is None
    assert check_incomplete("Find x from x + y = 5 and y = 2") is None


def test_single_unknown_equation_is_not_ambiguous():
    assert check_incomplete("Find x from x + 2 = 5") is None


def test_concept_question_is_not_misclassified():
    assert check_incomplete("What is an equation?") is None
