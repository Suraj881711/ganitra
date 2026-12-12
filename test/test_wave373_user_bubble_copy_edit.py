"""Wave 373: user bubble faltu bada khali; neeche copy+edit."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _index():
    return (ROOT / "templates" / "index.html").read_text(
        encoding="utf-8")


def _css():
    return (ROOT / "static" / "style.css").read_text(
        encoding="utf-8")


def test_user_bubble_compact_fit_content():
    css = _css()
    assert "body.chat-page .bubble.user {" in css
    assert "width: fit-content" in css
    assert "padding: 8px 12px 4px" in css
    assert "body.chat-page .bubble.user p { margin: 0; }" in css


def test_copy_and_edit_row_below_user_text():
    html = _index()
    assert 'actions.className = "msg-actions"' in html
    assert 'copyBtn.className = "msg-copy-btn"' in html
    assert "navigator.clipboard.writeText(text)" in html
    assert 'editBtn.className = "msg-edit-btn"' in html
    assert "startEditQuestion(div, text)" in html
    # Row text ke baad bubble ke andar judti hai.
    assert html.index("div.appendChild(p)") < \
        html.index("div.appendChild(actions)")


def test_edit_only_latest_copy_everywhere():
    html = _index()
    # Purana edit button hat-ta hai (sirf latest par pencil),
    # copy button kabhi remove nahi hota.
    assert "lastEditBtn.remove()" in html
    assert "lastCopyBtn" not in html


def test_stylesheet_version_bumped():
    base = (ROOT / "templates" / "base.html").read_text(
        encoding="utf-8")
    sw = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")
    assert "v='72'" in base
    assert "/static/style.css?v=72" in sw
    assert "ganitra-static-v46" in sw
