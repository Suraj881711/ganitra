"""Wave 121: the back button, set properly on every page.

Suraj (17 Nov 2026): "Back ka button achhe se set karo sabhi
jagah" + the binding design spec "Back nhi likhana, circle
nhi lagana, bs arrow lagao" — the control is a BARE ARROW:
no "Back" word, no pill/circle/box, just the ← glyph at the
top-left with an invisible 44px tap target (the localised
word survives only as the aria-label).

Pins: the Wave 60 map's logical-parent fixes (the sign-in
gate re-rendered by a failed login gets NO bar; /practice/
classic's parent is /practice; exam-mode intro/result live
under their paper; weak-topic practice/result live under
/weak-topics), the arrow-only rendered markup on the base
block AND both template overrides (Board test, full-paper
attempt), the bare-arrow CSS rule kept identical in
style.css and base.html's Wave-72 inline mirror, the print
views' bare-arrow way back, and the bumped delivery pins
(?v=43 / cache v19 — Wave 116 bumps to the same numbers in
its own tree; the second merge must go to v43/v20).
"""
import re
from pathlib import Path

import pytest

from app import _backnav_for_path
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
    signup = c.post("/signup", data={
        "name": "W121 Test Tester", "username": "w121.test.tester",
        "email": "w121.test.tester@example.test", "class": "10",
        "board": "CBSE", "goal": "Engineer", "hobby": "Football",
        "favourite": "Mango", "password": "w121-test-pass",
        "confirm": "w121-test-pass"})
    assert signup.status_code == 302
    return c


def _button_text(body):
    """The visible text of the rendered back button."""
    m = re.search(
        r'<button[^>]*class="backnav-btn"[^>]*>(.*?)</button>',
        body, re.S)
    assert m, "no backnav button rendered"
    inner = re.sub(r"<[^>]+>", "", m.group(1))
    return inner.strip(), m.group(0)


# --- the path map: Wave 121 logical-parent fixes ---------------

@pytest.mark.parametrize("path,want", [
    # The sign-in gate is a root screen, including when a
    # failed POST re-renders it at the POST's own path.
    ("/login", None),
    ("/signup", None),
    ("/login-favourite", None),
    ("/practice/classic", ("/practice", None)),
    ("/weak-topics", ("/", None)),
    ("/weak-topics/start", ("/weak-topics", None)),
    ("/weak-topics/submit", ("/weak-topics", None)),
])
def test_backnav_map_wave121(path, want):
    assert _backnav_for_path(path) == want


def test_backnav_map_paper_attempt_lives_under_its_paper():
    pid = papers_data.PAPERS[0]["id"]
    assert _backnav_for_path(f"/papers/{pid}/attempt") == \
        (f"/papers/{pid}", None)
    assert _backnav_for_path(f"/papers/{pid}/attempt/submit") == \
        (f"/papers/{pid}", None)
    # ...while the paper page itself still parents to the list.
    assert _backnav_for_path(f"/papers/{pid}") == ("/papers", None)


# --- the gate gets no bar, even after a failed login -----------

def test_signed_out_gate_has_no_bar(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    c = app.test_client()
    body = c.get("/").get_data(as_text=True)
    assert 'class="backnav-btn"' not in body
    # A failed login re-renders the gate at /login — still none.
    body = c.post("/login", data={
        "name": "Nobody Here", "password": "wrong-pass"}
    ).get_data(as_text=True)
    assert 'class="backnav-btn"' not in body


# --- rendered markup: bare arrow everywhere ---------------------

@pytest.mark.parametrize("path", [
    "/topics", "/chats", "/account", "/papers", "/board",
    "/board/10", "/history", "/parent-report", "/progress",
    "/practice", "/practice-mode", "/test", "/mistakes",
])
def test_inner_pages_use_menu_navigation_without_back_button(client, path):
    body = client.get(path).get_data(as_text=True)
    assert 'class="left-sidebar-toggle nav-menu-btn"' in body, path
    assert 'id="left-sidebar"' in body, path
    assert 'class="backnav-btn"' not in body, path



def test_paper_attempt_intro_uses_menu_navigation(client):
    pid = papers_data.PAPERS[0]["id"]
    body = client.get(f"/papers/{pid}/attempt").get_data(as_text=True)
    assert 'class="left-sidebar-toggle nav-menu-btn"' in body
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body



def test_classic_practice_uses_menu_navigation(client):
    body = client.get("/practice/classic").get_data(as_text=True)
    assert 'class="left-sidebar-toggle nav-menu-btn"' in body
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body



def test_board_test_override_uses_menu_navigation(client):
    body = client.post("/board/test/start", data={
        "class_num": "10", "slug": "quadratic-equations"
    }).get_data(as_text=True)
    assert 'class="left-sidebar-toggle nav-menu-btn"' in body
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body



def test_full_paper_attempt_override_uses_menu_navigation(client):
    pid = papers_data.PAPERS[0]["id"]
    client.get(f"/papers/{pid}/attempt")
    body = client.post(f"/papers/{pid}/attempt/start").get_data(as_text=True)
    assert 'class="left-sidebar-toggle nav-menu-btn"' in body
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body



def test_answer_page_uses_menu_navigation(client):
    body = client.post("/solve", data={"question": "2 + 2"}).get_data(as_text=True)
    assert 'class="left-sidebar-toggle nav-menu-btn"' in body
    assert 'id="left-sidebar"' in body
    assert 'class="backnav-btn"' not in body



def test_weak_practice_uses_menu_navigation(client):
    client.post("/test/start", json={"class_num": 10, "topic": "arithmetic"})
    client.post("/test/submit", json={
        "answers": ["definitely-wrong"] * 10, "time_taken": 42})
    body = client.post("/weak-topics/start").get_data(as_text=True)
    assert 'class="backnav-btn"' not in body



def _backnav_btn_rule(text):
    m = re.search(r"\.backnav-btn\s*\{(.*?)\}", text, re.S)
    assert m, ".backnav-btn rule missing"
    return re.sub(r"\s+", " ", m.group(1)).strip()


def test_old_back_button_styles_are_not_shipped():
    css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
    base = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
    assert ".backnav-btn" not in css
    assert ".backnav-btn" not in base



def test_templates_carry_no_visible_back_word():
    for name in ("base.html", "board_test.html",
                 "full_paper_attempt.html"):
        text = (ROOT / "templates" / name).read_text(
            encoding="utf-8")
        assert "</span> {{ t.nav_back }}</button>" not in text, name


# --- print views: bare arrow too ---------------------------------

def test_print_views_do_not_ship_retired_back_links(client):
    client.post("/solve", data={"question": "2 + 2"})
    body = client.get("/solution/print").get_data(as_text=True)
    assert 'class="print-back"' not in body
    body = client.get("/progress/print").get_data(as_text=True)
    assert 'class="print-back"' not in body


# --- pins ----------------------------------------------------------

def test_delivery_pins_bumped_for_new_css():
    base = (ROOT / "templates" / "base.html").read_text(
        encoding="utf-8")
    sw = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")
    assert "v='75'" in base
    assert 'GANITRA_CACHE = "ganitra-static-v49"' in sw
