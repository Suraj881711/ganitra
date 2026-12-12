"""Wave 354 full-check fixes (12 Dec 2026)."""
from board_data import get_chapter
from board_quiz import generate_chapter_questions
from solver.router import solve_question


def test_circles_practice_is_circles_only_no_duplicates():
    for seed in range(6):
        qs = generate_chapter_questions("circles", count=7, seed=seed)
        assert len(qs) == 7
        texts = [q["question"] for q in qs]
        assert len(set(texts)) == 7
        for text in texts:
            low = text.lower()
            assert "circle" in low or "tangent" in low \
                or "semicircle" in low
            assert "triangle" not in low
            assert "rectangle" not in low
            assert "cube" not in low


def test_circles_chapter_maps_to_circles_topic():
    assert get_chapter(10, "circles")["topic"] == "circles"
    assert get_chapter(10, "areas-related-to-circles")["topic"] \
        == "circles"
    assert get_chapter(9, "circles")["topic"] == "circles"


def test_hinglish_substitution_not_letter_soup():
    cases = {
        "Agar x ki value 5 ho toh 3x+2 kya hoga?": "17",
        "x ki value 5 hai, 3x+2 kitna hoga": "17",
        "agar x = 5 ho toh x^2+1 batao": "26",
        "If x is 5, what is 3x+2?": "17",
        "Agar y ki value 1/2 ho toh 4y+3 kya hoga?": "5",
    }
    for q, want in cases.items():
        assert solve_question(q)["answer"] == want, q


def test_sw_precache_matches_stylesheet_pin():
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    base = (root / "templates" / "base.html").read_text()
    sw = (root / "static" / "sw.js").read_text()
    import re
    pin = re.search(r"filename='style\.css', v='(\d+)'", base)
    assert pin and f"/static/style.css?v={pin.group(1)}" in sw
