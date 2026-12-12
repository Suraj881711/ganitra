"""Wave 355: Topics notation + papers marks display.

Papers list/intro/attempt headers showed the stored-question
marks sum, so attempt-any papers read e.g. "138 questions ·
200 marks" for a 100-mark BSEB paper, and papers with omitted
questions understated their printed total. Display now uses
max_marks (printed total); grading keeps the stored sum.

Topics cards printed solver syntax (x^2, sqrt(3), pi, <=) like
code; display converts to textbook notation (x², √(3), π, ≤).
"""
import re

import papers_data
import topics_data
from notation import pretty_notation


def test_display_marks_is_printed_total():
    for paper in papers_data.PAPERS:
        if paper.get("max_marks"):
            assert papers_data.paper_display_marks(paper) == \
                paper["max_marks"], paper["id"]
        else:
            assert papers_data.paper_display_marks(paper) == \
                papers_data.paper_total_marks(paper), paper["id"]


def test_attempt_any_paper_not_doubled():
    paper = papers_data.get_paper("bseb-10-2025")
    assert papers_data.paper_total_marks(paper) == 200
    assert papers_data.paper_display_marks(paper) == 100


def test_pretty_notation():
    assert pretty_notation("Simplify 16^(3/4)") == \
        "Simplify 16⁽³ᐟ⁴⁾"
    assert pretty_notation("x^2 + sqrt(3), pi = 22/7") == \
        "x² + √(3), π = 22/7"
    assert pretty_notation("a^(-x) <= 5, 2 * 3") == \
        "a⁽⁻ˣ⁾ ≤ 5, 2 × 3"
    assert pretty_notation("Find the HCF of 12 and 18") == \
        "Find the HCF of 12 and 18"


def test_no_raw_solver_notation_on_topics():
    for class_num in topics_data.CLASS_NUMBERS:
        for topic in topics_data.topics_for_class(class_num):
            text = " ".join(
                pretty_notation(x) for x in
                [topic["name"], topic["starter"], topic["answer"],
                 topic["idea"]] + topic["steps"])
            assert not re.search(r"\^|\bsqrt\b|<=|>=", text), \
                (class_num, topic["slug"], text[:120])
