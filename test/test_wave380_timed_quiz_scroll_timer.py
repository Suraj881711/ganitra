"""Wave 380: timed quiz start par pehle questions dikhe (scroll),
timer tabhi chale — questions screen se neeche hote hue timer
pehle se nahi ghatega."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _read(name):
    return (ROOT / "templates" / name).read_text(encoding="utf-8")


def test_practice_quiz_scrolls_to_questions_before_timer():
    body = _read("practice.html")
    assert 'id="quiz-start"' in body
    # Timer page load par seedha nahi chalta.
    assert "var start = Date.now();" not in body
    assert "var tick = setInterval" not in body
    scroll = body.index('anchor.scrollIntoView({block: "start"})')
    begin = body.index("beginTimer();", scroll)
    assert scroll < begin
    # Scroll paint ke baad hota hai, phir hi timer.
    assert body.count("requestAnimationFrame") >= 2


def test_board_test_scrolls_to_questions_before_timer():
    body = _read("board_test.html")
    assert 'id="quiz-start"' in body
    assert "var start = Date.now();" not in body
    assert "var tick = setInterval" not in body
    scroll = body.index('anchor.scrollIntoView({block: "start"})')
    begin = body.index("beginTimer();", scroll)
    assert scroll < begin
    # Questions na ho to form null hai — timer/script crash nahi.
    assert "if (tick !== null || !form) return;" in body


def test_chapter_test_shows_paper_then_scrolls_then_timer():
    body = _read("test.html")
    shown = body.index("paper.hidden = false;")
    scroll = body.index('paper.scrollIntoView({block: "start"})', shown)
    begin = body.index("startTimer();", scroll)
    assert shown < scroll < begin
    # Dobara startTimer call se do interval nahi bante.
    assert "if (tick) return;" in body
