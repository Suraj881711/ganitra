"""Wave 381 (Suraj, 12 Dec 2026): send ke baad answer left
shift hokar sidebar ke neeche chala jata tha, reload par
sahi. Jad: chaudi formula/table chat-scroll ko horizontally
scroll kar deti thi (overflow-x:hidden box bhi focus /
scrollIntoView se scrollLeft le leta hai); reload par
scrollLeft reset. Fix: sidebar offset pakka (!important),
chat area overflow-x:clip, bubble column ke andar, chaudi
cheez apne andar scroll, JS scrollLeft hamesha zero.
Design/icons/menu same."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
MENU = (ROOT / "templates" / "_menu.html").read_text(encoding="utf-8")
BASE = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
CSS = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
SW = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")


def test_sidebar_offset_cannot_be_overridden():
    assert "body{padding-left:var(--left-sidebar-w)!important}" in MENU
    assert ("body.chat-page{padding-left:"
            "var(--left-sidebar-w,260px)!important}") in INDEX
    assert "padding-left: var(--left-sidebar-w, 260px) !important" in CSS


def test_chat_area_never_scrolls_sideways():
    assert "body.chat-page .chat-scroll{overflow-x:clip!important}" in INDEX
    assert "body.chat-page .chat-scroll { overflow-x: clip !important; }" in CSS
    # Bubble/column apni jagah ke andar, chaudi cheez apne andar.
    assert ".chat-log>*{min-width:0!important;max-width:100%!important" in INDEX
    assert ".answer-wrap,body.chat-page .bubble{min-width:0!important" in INDEX
    assert "mjx-container,body.chat-page .bubble table" in INDEX


def test_js_keeps_horizontal_scroll_zero():
    # scrollLog, aligner aur scrollIntoViewSafe — teeno jagah.
    assert INDEX.count("scroller.scrollLeft = 0") >= 3
    assert INDEX.count("log.scrollLeft = 0") >= 3
    assert 'inline: "nearest"' in INDEX


def test_stylesheet_pin_bumped():
    assert "v='75'" in BASE
    assert "/static/style.css?v=75" in SW
    assert "ganitra-static-v49" in SW
