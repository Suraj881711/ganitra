"""Wave 380: Parent Report asked/answered sahi, Progress jaisa.

Jad: answered har answered bot turn ginta tha (ek sawal ke
extra/guided bot jawab bhi), isliye answered asked se zyada
ho sakta tha; aur Parent par percent asked wali line me
chipka tha ("Questions asked: 36 · 72%") jo "72% sahi hue"
padhta tha. Ab answered sawal-wise paired hai, retry
duplicate sawal ek hi hai, aur Parent par Progress wale hi
do card + wahi labels + wahi saaf rate line hai.
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")

ANS = {"answer": "4", "op": "arithmetic"}
NOT = {"answer": "card", "fallback_kind": "not_found"}


def _u(text):
    return {"role": "user", "text": text}


def _b(data):
    return {"role": "bot", "data": data}


def test_thread_counts_paired_not_bot_turns():
    import progress
    # Ek sawal, teen bot jawab: answered 1, 3 nahi.
    assert progress._thread_counts(
        [_u("2+2?"), _b(ANS), _b(ANS), _b(ANS)]) == (1, 1)
    # Bot pehle (greeting/guide), sawal baad me, jawab nahi.
    assert progress._thread_counts(
        [_b(ANS), _u("2+2?")]) == (1, 0)
    # Not-found ke baad asal jawab: wahi sawal answered.
    assert progress._thread_counts(
        [_u("2+2?"), _b(NOT), _b(ANS)]) == (1, 1)
    # Do sawal, ek jawab: 2 asked, 1 answered.
    assert progress._thread_counts(
        [_u("2+2?"), _u("3+3?"), _b(ANS)]) == (2, 1)


def test_retry_duplicate_question_counts_once():
    import progress
    # Server-slow retry: wahi sawal bina jawab ke dobara.
    assert progress._thread_counts(
        [_u("2+2?"), _u("2+2?"), _b(ANS)]) == (1, 1)
    # Jawab ke baad wahi sawal phir: naya sawal hai.
    assert progress._thread_counts(
        [_u("2+2?"), _b(ANS), _u("2+2?"), _b(ANS)]) == (2, 2)
    # Khaali turn sawal nahi.
    assert progress._thread_counts(
        [_u("  "), _b(ANS)]) == (0, 0)


def test_collect_progress_answered_never_above_asked(
        tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "u.db"))
    import accounts
    import chats
    import progress
    uid, _ = accounts.create_user(
        "w380tester", "8", "CBSE", 8, "test-pass-123",
        "", "", "", email="w380@example.com")
    chat = chats.create_chat(uid)
    chats.save_chat(uid, chat["id"], [
        _u("2+2?"), _b(ANS), _b(ANS),          # extra bot jawab
        _u("3+3?"), _u("3+3?"), _b(NOT),       # retry, jawab nahi
        _u("4+4?"), _b(ANS)])
    record = progress.collect_progress(uid)
    assert record["asked"] == 3
    assert record["answered"] == 2
    assert record["answered"] <= record["asked"]
    assert record["answered_pct"] == 67
    # Weekly asked bhi total asked jitna hi.
    assert sum(w["count"] for w in record["weeks"]) == 3


def test_parent_report_same_cards_labels_rate_as_progress():
    with open(os.path.join(ROOT, "templates",
                           "parent_report.html"),
              encoding="utf-8") as fh:
        parent = fh.read()
    with open(os.path.join(ROOT, "templates",
                           "progress.html"),
              encoding="utf-8") as fh:
        prog = fh.read()
    # Wahi labels, wahi order (asked pehle), wahi rate line.
    for label in ("t.progress_asked_label",
                  "t.progress_answered_label",
                  "t.progress_rate_text"):
        assert label in parent and label in prog
    assert parent.index("t.progress_asked_label") < \
        parent.index("t.progress_answered_label")
    # Percent asked wali line me chipka nahi raha.
    assert "asked_count }} · {{ answered_pct }}%" not in parent
    # WhatsApp share me bhi asked + answered + rate.
    assert "REPORT.labels.asked" in parent
    assert "REPORT.labels.rate" in parent
    with open(os.path.join(ROOT, "app.py"),
              encoding="utf-8") as fh:
        app = fh.read()
    assert 'answered_count = record["answered"]' in app
