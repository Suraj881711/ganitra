"""Wave 354: duplicate chat steps / unit / reply overlap.

User check (12 Dec 2026): the circle answer repeated the
pi-choice explanation under both parts, the circumference
lost its unit ("(b)44"), and the per-step reply arrows
floated in a staircase overlapping the answer box.

Pins: solver output carries the pi note once and units on
every closing step; the chat display layer drops
consecutive duplicate steps and repeat pi-notes; the reply
button is inline (never float/absolute).
"""
import re
from pathlib import Path

from solver.router import solve_question

ROOT = Path(__file__).resolve().parent.parent


def test_circle_multipart_pi_note_once_and_units():
    r = solve_question(
        "A circle has radius 7 cm. Find its area and "
        "circumference. Use pi = 22/7.")
    assert r["answer"] == "(a) 154 cm²; (b) 44 cm"
    steps = [str(s) for s in r["steps"]]
    pi_notes = [s for s in steps
                if re.match(r"(\([a-z]\) )?take pi =", s, re.I)]
    assert len(pi_notes) == 1
    assert len(steps) == len(set(steps))
    assert "= 154 cm²" in steps
    assert "= 44 cm" in steps


def test_chat_display_dedupes_steps():
    html = (ROOT / "templates" / "index.html").read_text(
        encoding="utf-8")
    assert "Duplicate-step guard" in html
    assert "seenPiNote" in html


def test_reply_button_never_floats_or_overlaps():
    css = (ROOT / "static" / "style.css").read_text(
        encoding="utf-8")
    block = re.search(r"\.step-reply-btn \{(.*?)\n\}", css, re.S)
    assert block
    body = re.sub(r"/\*.*?\*/", "", block.group(1), flags=re.S)
    assert "float:" not in body
    assert "position: absolute" not in body
    assert "display: inline-flex" in body
