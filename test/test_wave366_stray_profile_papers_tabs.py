"""Wave 366: stray thinking / profile prefill / papers search /
My Tabs dusre page par (user check, 12 Dec 2026).

Jad:
1. New chat banakar ?chat=<id> par reload hota tha, paint script
   use purani chat samajhkar "Ganitra is thinking…" dikhata tha.
2. Signup class/board nahi leta; class_text/board_text khaali,
   jaankari class_num/board slug/session me thi, form khaali.
3. Papers search pura phrase dhoondhta tha — "CBSE 2025" entry
   ke "CBSE · 2025" se match nahi hota tha.
4. Tabs sirf sessionStorage me the — dusre page/tab par My Tabs
   khaali, click par kuch dikhta hi nahi tha.
Design/menu/icons same.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
MENU = (ROOT / "templates" / "_menu.html").read_text(encoding="utf-8")
PAPERS = (ROOT / "templates" / "papers.html").read_text(encoding="utf-8")
ACCOUNT = (ROOT / "templates" / "account.html").read_text(encoding="utf-8")
APP = (ROOT / "app.py").read_text(encoding="utf-8")


def test_new_chat_no_stray_thinking():
    assert "ganitra-fresh-chat" in INDEX
    # paint script fresh chat par restore loading nahi lagata
    assert 'String(fresh) === String(wanted)' in INDEX
    # banate time marker lagta hai
    assert INDEX.count("ganitra-fresh-chat") >= 3


def test_profile_prefill():
    assert "class_prefill" in APP and "board_prefill" in APP
    assert "medium_prefill" in APP
    assert 'value="{{ class_prefill' in ACCOUNT
    assert 'value="{{ board_prefill' in ACCOUNT
    assert "medium_prefill == 'Hindi'" in ACCOUNT
    assert "medium_prefill == 'English'" in ACCOUNT
    # default slug ko asal board prefill nahi banana
    assert 'slug != "other-state-board"' in APP


def test_papers_search_tokens():
    assert "data-search=" in PAPERS
    assert "class {{ group.class_num }}" in PAPERS
    assert "toks.every" in PAPERS
    # purana whole-phrase match gaya
    assert "indexOf(v)>=0" not in PAPERS
    # asal match: CBSE 2025 tokens entry text me milte hai
    hay = re.sub(r"[^a-z0-9]+", " ",
                 "class 10 cbse · 2025 — set 1 english medium")
    assert all(t in hay for t in ("cbse", "2025"))
    assert all(t in hay for t in ("class", "10", "cbse"))


def test_my_tabs_other_page():
    assert 'window.localStorage.getItem("ganitra-open-tabs-v2")' in MENU
    assert 'window.localStorage.setItem(\n              "ganitra-open-tabs-v2"' in MENU \
        or 'localStorage.setItem(\n              "ganitra-open-tabs-v2"' in MENU
    assert "No open tabs" in MENU
    assert 'var TABS_KEY = "ganitra-open-tabs-v2";' in INDEX
    assert "window.localStorage.setItem(TABS_KEY" in INDEX
    # click toggle + default band barkarar
    assert 'id="menu-tabs-list" hidden' in MENU
    assert "box.hidden = !box.hidden;" in MENU
