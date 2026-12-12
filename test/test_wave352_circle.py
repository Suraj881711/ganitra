"""Wave 352 — circle diagram + unit + repeat (live check).

"A circle has radius 7 cm. Find its area and circumference.
Use pi = 22/7." served "(a) 154 cm²; (b) 44 cm" but:
  * no labelled diagram (figures.py only knew single-ask ops,
    the two-ask result is op multipart223);
  * closing steps dropped the unit ("= 154", "= 44");
  * the pi-choice note was repeated under both parts;
  * the Hindi two-ask lost सेमी entirely ("(a) 154; (b) 44").
"""
from figures import figure_for
from solver.router import solve_question

Q = ("A circle has radius 7 cm. Find its area and "
     "circumference. Use pi = 22/7.")


def test_two_ask_circle_diagram_unit_no_repeat():
    r = solve_question(Q)
    assert r["answer"] == "(a) 154 cm²; (b) 44 cm"
    steps = r["steps"]
    assert steps.count(
        "(a) Take pi = 22/7 here — radius 7 is a multiple "
        "of 7, so the answer comes out exact.") == 1
    assert not any(s.startswith("(b) Take pi")
                   for s in steps)
    assert "= 154 cm²" in steps
    assert "= 44 cm" in steps
    fig = figure_for(Q, r)
    assert fig is not None
    assert fig["caption"] == "Circle: radius 7 cm"
    assert "r = 7 cm" in fig["svg"]


def test_single_circle_step_unit_and_diagram():
    q = "A circle has radius 7 cm. Find its circumference."
    r = solve_question(q)
    assert r["answer"] == "44 cm"
    assert r["steps"][-1] == "= 44 cm"
    assert figure_for(q, r)["caption"] == \
        "Circle: radius 7 cm"


def test_no_unit_no_invented_unit():
    q = "A circle has radius 7. Find its area and circumference."
    r = solve_question(q)
    assert r["answer"] == "(a) 154; (b) 44"
    assert "= 154" in r["steps"]
    assert "= 44" in r["steps"]
    assert figure_for(q, r)["caption"] == "Circle: radius 7"


def test_hindi_two_ask_keeps_unit():
    q = "वृत्त की त्रिज्या 7 सेमी है, क्षेत्रफल और परिधि ज्ञात करो"
    r = solve_question(q)
    assert r["answer"] == "(a) 154 cm²; (b) 44 cm"
    assert "= 154 cm²" in r["steps"]
    assert "= 44 cm" in r["steps"]
    assert figure_for(q, r)["caption"] == \
        "Circle: radius 7 cm"


def test_rectangle_two_ask_diagram_and_step_units():
    q = ("Find the area and perimeter of a rectangle whose "
         "length is 8 cm and breadth is 5 cm")
    r = solve_question(q)
    assert r["answer"] == "(a) 40 cm²; (b) 26 cm"
    assert r["steps"][-1].endswith("= 26 cm")
    assert figure_for(q, r)["caption"] == \
        "Rectangle: length 8 cm, breadth 5 cm"


def test_wrong_multipart_value_gets_no_diagram():
    r = solve_question(Q)
    bad = dict(r, answer="(a) 154 cm²; (b) 45 cm")
    assert figure_for(Q, bad) is None
