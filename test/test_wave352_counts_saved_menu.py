"""Wave 352: Progress count / Saved / menu consistency.

Progress, Parent Report aur stats ek hi canonical record
(progress.collect_progress) se aate hai; khaali/whitespace
chat count nahi hoti; Saved page Mistake Notebook ka renamed
page nahi lagta; menu me My Tabs/Recents galat active nahi.
"""
import os


def test_progress_counts_one_snapshot(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "u.db"))
    import accounts
    import chats
    import progress

    uid, _ = accounts.create_user(
        "w352tester", "8", "CBSE", 8, "test-pass-123",
        "", "", "", email="w352@example.com")
    chat = chats.create_chat(uid)
    chats.save_chat(uid, chat["id"], [
        {"role": "user", "text": "  "},
        {"role": "bot", "data": {"answer": "x"}}])
    record = progress.collect_progress(uid)
    assert (record["asked"], record["answered"],
            record["chats"]) == (0, 0, 0)
    # A bot-only/blank-question thread is reused without losing its
    # saved messages; only a real user question makes a new thread.
    new_chat = chats.create_chat(uid)
    assert new_chat["id"] == chat["id"]
    assert new_chat["messages"] == [
        {"role": "user", "text": "  "},
        {"role": "bot", "data": {"answer": "x"}},
    ]
    assert chats.get_chat(uid, chat["id"])["messages"] == new_chat["messages"]
    chats.save_chat(uid, new_chat["id"], [
        {"role": "user", "text": "2+2?"},
        {"role": "bot", "data": {"answer": "4"}},
        {"role": "user", "text": "3+3?"},
        {"role": "bot", "data": {"answer": "6",
                                 "fallback_kind": "not_found"}},
        {"role": "bot", "data": {"answer": "extra"}}])
    record = progress.collect_progress(uid)
    assert record["asked"] == 2
    assert record["answered"] == 2
    assert record["chats"] == 1
    assert record["answered_pct"] == 100  # kabhi 100 se upar nahi
    assert sum(w["count"] for w in record["weeks"]) == 2


def test_saved_and_menu_templates():
    root = os.path.join(os.path.dirname(__file__), "..")
    saved = open(os.path.join(
        root, "templates", "mistakes.html"),
        encoding="utf-8").read()
    # The page is translated at render time; assert the template's
    # canonical translation keys rather than stale English copy.
    assert "{{ t.saved_questions_title }}" in saved
    assert "{{ t.saved_view_empty }}" in saved
    assert 'name="next" value="/saved"' in saved
    menu = open(os.path.join(
        root, "templates", "_menu.html"), encoding="utf-8").read()
    assert 'a.id !== "menu-my-tabs"' in menu
    assert 'window.location.hash === "#settings"' in menu
    assert "white-space:normal;overflow-wrap:anywhere" in menu
    app = open(os.path.join(root, "app.py"),
               encoding="utf-8").read()
    # Parent/stats bhi Progress wala hi record padhte hai.
    assert app.count("progress_mod.collect_progress") >= 3
