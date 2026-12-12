"""Wave 362: answer steps spacing compact (Suraj screenshot,
12 Dec 2026 — steps ke beech space zyada thi)."""
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..")


def _read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def test_steps_compact_spacing():
    css = _read("static", "style.css")
    block = css.split("Wave 362", 1)[1]
    assert "body.chat-page .bubble ol.steps li" in block
    assert "margin: 2px 0; line-height: 1.45;" in block
    # Answer box se gap hai, chipka nahi.
    assert "body.chat-page .bubble .answer-big { margin-top: 8px; }" in block


def test_reply_arrow_inline_no_overlap():
    css = _read("static", "style.css")
    block = css.split("Wave 362", 1)[1]
    assert "min-width: 24px; min-height: 24px;" in block
    # Arrow inline hi rahe — float/absolute wapas nahi aana chahiye.
    btn = re.search(r"\.step-reply-btn \{([^}]*)\}", css).group(1)
    assert "float:" not in btn
    assert "position: absolute" not in btn
    assert "display: inline-flex" in btn


def test_stylesheet_version_bumped():
    base = _read("templates", "base.html")
    assert "filename='style.css', v='70'" in base
    sw = _read("static", "sw.js")
    assert "/static/style.css?v=70" in sw
    assert "ganitra-static-v44" in sw
