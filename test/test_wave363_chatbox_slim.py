"""Wave 363: chatbox patla (Suraj screenshot 12 Dec 2026).

Shuru me slim pill: bar padding 4px, icons/textarea 32px ek
line ek size, andar wala border-pill nahi. Likhne par
auto-grow barkarar. Keyboard open par 30px.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
BASE = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
SW = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")


def test_slim_bar_and_icons_one_line():
    assert "padding:4px 8px!important;border-radius:22px!important" in INDEX
    assert "flex:0 0 32px!important;width:32px!important;height:32px!important" in INDEX
    assert "flex-wrap:nowrap!important" in INDEX
    # purani moti height wapas na aaye
    assert "min-height:38px!important;margin:0!important}" not in INDEX


def test_textarea_no_inner_pill_and_autogrow():
    assert "min-height:32px!important" in INDEX
    assert "border:0!important" in INDEX
    # likhne par zarurat se badhe (auto-grow JS barkarar)
    assert "Math.min(box.scrollHeight, 128)" in INDEX


def test_keyboard_open_slimmer():
    assert "body.chat-page .mkb-open-wrap .chat-bar{padding:3px 7px!important" in INDEX
    assert "flex:0 0 30px!important;width:30px!important;height:30px!important" in INDEX
    assert ".mkb-open-wrap .chat-bar{padding:3px 7px!important" in INDEX


def test_css_and_cache_bump():
    assert "body.chat-page .chat-bar { padding: 4px 8px; border-radius: 22px; }" in CSS
    assert "v='71'" in BASE
    assert "style.css?v=71" in SW
    assert "ganitra-static-v45" in SW
