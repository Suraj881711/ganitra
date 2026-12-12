"""Wave 375 (Suraj, 12 Dec 2026): server-slow par retry se
question bubble duplicate hota tha, failure bubble par Retry
button nahi tha, aur Roman-Hindi do-akshar shabd (ko/se/ki/ka)
maths samajhkar italic render hote the."""

from pathlib import Path

from notation import texify_line

ROOT = Path(__file__).resolve().parent.parent


def _index():
    return (ROOT / "templates" / "index.html").read_text(
        encoding="utf-8")


def test_hindi_words_never_texified_italic():
    for line in (
        "x ko 5 se guna karo = 25",
        "dono taraf se 7 ghatao: 3x = 15",
        "y ka maan 2 hai, 4y = 8",
        "x = 5 ho to 2x = 10",
    ):
        out = texify_line(line)
        for word in ("ko", "se", "ka", "ho"):
            assert "\\(" + word not in out, (line, out)
            assert word + "\\)" not in out, (line, out)
    # Asli maths ab bhi typeset hota hai.
    assert "\\(3x = 15\\)" in texify_line(
        "dono taraf se 7 ghatao: 3x = 15")
    assert "\\(xy + ac = 10\\)" in texify_line("xy + ac = 10")


def test_failure_bubble_has_retry_button():
    html = _index()
    assert "function addFailureBubble(question, text, retryFn)" in html
    assert 'retry.className = "hero-solve retry-btn"' in html
    assert "addFailureBubble(question, CHAT.serverSlow" in html
    assert "addFailureBubble(question, CHAT.offlineNote" in html


def test_retry_never_duplicates_question():
    html = _index()
    assert "var pendingRetry = null;" in html
    assert "var lastFailed = null;" in html
    assert "function armRetry(question, bubble)" in html
    # Submit handler retry pehchanta hai aur user bubble +
    # stored record dobara nahi jodta.
    assert "pendingRetry.question === question" in html
    assert "lastFailed.question === question" in html
    assert "if (!isRetryTurn) {" in html
    # Error-card retry bhi wahi raasta leta hai (purana seedha
    # box+submit duplicate karta tha).
    assert "armRetry(question, div);" in html
