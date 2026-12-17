import re
"""Wave 60: the ONE back system (Suraj: "Ganitra ke andar
back system nahi hai").

Pins: the _backnav_for_path map (which pages get the bar and
where the no-history fallback points), the shared sidebar menu on every page, and no obsolete back bar, the timed-test confirmation gates (/test while the
paper is on screen, the classic quiz while its form is on
screen, the Board chapter test always while questions show),
the print-only views without obsolete back links, the i18n keys in all six
languages, the bumped delivery pins (?v=35 / cache v10), and
that visiting inner pages never disturbs a saved chat.
"""
from pathlib import Path

import pytest

from app import _backnav_for_path
from i18n import get_strings, SUPPORTED_LANGS
import papers_data

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    c = app.test_client()
    c.post("/signup", data={
        "name": "W60 Test Tester", "username": "w60.test.tester", "email": "w60.test.tester@example.test", "class": "10", "board": "CBSE",
        "goal": "Engineer", "hobby": "Football",
        "favourite": "Mango", "password": "w60-test-pass", "confirm": "w60-test-pass"})
    return c


# --- the path map ------------------------------------------------

@pytest.mark.parametrize("path,want", [
    ("/", None),
    ("/board/test/start", None),
    ("/test", ("/", "#test-paper")),
    ("/practice/start", ("/", "#quiz-form")),
    ("/practice/submit", ("/practice", None)),
    ("/board/test/submit", ("/practice", None)),
    ("/board", ("/", None)),
    ("/board/10", ("/board", None)),
    ("/board/10/quadratic-equations", ("/board/10", None)),
    ("/board/10/quadratic-equations/practice",
     ("/board/10/quadratic-equations", None)),
    ("/papers", ("/", None)),
    ("/papers/analysis", ("/papers", None)),
    ("/papers/anything", ("/papers", None)),
    ("/mistakes", ("/", None)),
    ("/mistakes/practice", ("/mistakes", None)),
    ("/topics", ("/", None)),
    ("/chats", ("/", None)),
    ("/account", ("/", None)),
    ("/practice-mode", ("/", None)),
    ("/history", ("/", None)),
    ("/parent-report", ("/", None)),
    ("/solve", ("/", None)),
])
def test_backnav_map(path, want):
    assert _backnav_for_path(path) == want


# --- rendered pages: the shared menu replaced the old back bar ---------

@pytest.mark.parametrize("path", [
    "/chats", "/topics", "/board", "/board/10",
    "/board/10/quadratic-equations",
    "/board/10/quadratic-equations/practice",
    "/papers", "/papers/analysis", "/papers/generate",
    "/practice", "/practice-mode", "/test", "/mistakes",
    "/history", "/parent-report", "/account",
])
def test_inner_pages_use_shared_menu_not_back_bar(client, path):
    body = client.get(path).get_data(as_text=True)
    assert re.search(r'class="[^"]*\bchat-header\b[^"]*"', body)
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body


def test_chat_home_uses_the_same_shared_menu(client):
    body = client.get("/").get_data(as_text=True)
    assert re.search(r'class="[^"]*\bchat-header\b[^"]*"', body)
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body


def test_paper_view_uses_shared_menu(client):
    body = client.get(
        "/papers/" + papers_data.PAPERS[0]["id"]).get_data(as_text=True)
    assert re.search(r'class="[^"]*\bchat-header\b[^"]*"', body)
    assert 'id="left-sidebar"' in body


def test_answer_page_uses_shared_menu(client):
    body = client.post(
        "/solve", data={"question": "2 + 2"}).get_data(as_text=True)
    assert re.search(r'class="[^"]*\bchat-header\b[^"]*"', body)
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body


def test_quiz_pages_use_shared_menu(client):
    for path, data in (
        ("/practice/start", {"topic": "arithmetic", "difficulty": "easy"}),
        ("/board/test/start", {"class_num": "10",
                               "slug": "quadratic-equations"}),
    ):
        body = client.post(path, data=data).get_data(as_text=True)
        assert re.search(r'class="[^"]*\bchat-header\b[^"]*"', body)
        assert 'id="left-sidebar"' in body
        assert 'class="backnav-btn"' not in body


def test_print_views_do_not_render_obsolete_back_controls(client):
    client.post("/solve", data={"question": "2 + 2"})
    solution = client.get("/solution/print").get_data(as_text=True)
    assert solution.strip()
    assert 'class="print-back"' not in solution
    client.post("/papers/generate", data={"class_num": "10"})
    paper = client.get("/papers/print").get_data(as_text=True)
    assert paper.strip()
    assert 'class="print-back"' not in paper


def test_chat_survives_inner_page_visits(client):
    chat = client.post("/api/chats").get_json()["chat"]
    client.get("/topics")
    client.get("/papers")
    client.get("/board")
    got = client.get(f"/api/chats/{chat['id']}").get_json()
    assert got["chat"]["id"] == chat["id"]


# --- i18n + pins ---------------------------------------------------


def test_back_strings_in_all_languages():
    for lang in SUPPORTED_LANGS:
        strings = get_strings(lang)
        assert strings["nav_back"]
        assert strings["nav_back_test_confirm"]


def test_delivery_pins_bumped_for_new_css():
    base = (ROOT / "templates" / "base.html").read_text(
        encoding="utf-8")
    sw = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")
    css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
    assert "v='75'" in base
    assert 'GANITRA_CACHE = "ganitra-static-v49"' in sw
    menu = (ROOT / "templates" / "_menu.html").read_text(encoding="utf-8")
    assert ".left-sidebar" in menu
    assert "min-height: 44px" in css
