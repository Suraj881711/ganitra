"""Phase 1: delete_group cleanup + AI-mute on closed group.

Hard delete must leave no orphan rows (members/posts/reactions/reports/
pins/polls/votes/tasks/presence/typing/pending phones) and the invite
code must die with the group. AI-mute is group-level admin housekeeping:
allowed on a closed group, but posting stays refused either way.
"""
import os
import sqlite3

import pytest
import groups as study_groups


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "ganitra.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    for key in ("GANITRA_GEMINI_API_KEY", "GANITRA_GROQ_API_KEY",
                "GANITRA_OPENROUTER_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app


def _signup(app, name, phone=None):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    resp = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test", "class": "8", "board": "CBSE",
        "password": "group-page-auth-test", "confirm": "group-page-auth-test",
    }, follow_redirects=False)
    assert resp.status_code == 302
    if phone:
        client.post("/groups/phone", data={"phone": phone})
    return client


def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]


def _counts(gid):
    conn = sqlite3.connect(os.environ["GANITRA_DB_PATH"])
    try:
        tables = {r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        out = {}
        for table, where in [
                ("study_groups", "id"), ("group_members", "group_id"),
                ("group_posts", "group_id"), ("group_reports", "group_id"),
                ("group_pins", "group_id"), ("group_polls", "group_id"),
                ("group_tasks", "group_id"), ("group_presence", "group_id"),
                ("group_typing", "group_id"),
                ("group_pending_phones", "group_id")]:
            out[table] = conn.execute(
                f"SELECT COUNT(*) FROM {table} WHERE {where} = ?",
                (gid,)).fetchone()[0] if table in tables else 0
        out["group_reactions"] = conn.execute(
            "SELECT COUNT(*) FROM group_reactions WHERE post_id IN "
            "(SELECT id FROM group_posts WHERE group_id = ?)",
            (gid,)).fetchone()[0] if "group_reactions" in tables else 0
        out["group_poll_votes"] = conn.execute(
            "SELECT COUNT(*) FROM group_poll_votes WHERE poll_id IN "
            "(SELECT id FROM group_polls WHERE group_id = ?)",
            (gid,)).fetchone()[0] if "group_poll_votes" in tables else 0
        return out
    finally:
        conn.close()


def test_delete_group_leaves_no_orphans_and_invite_dies(app):
    owner = _signup(app, "Cleanup Owner", "9866666667")
    member = _signup(app, "Cleanup Member", "9877777778")
    owner.post("/groups/create", data={
        "name": "Cleanup Group",
        "member_phones": "9877777778, 9888888889"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    code = study_groups.invite_code_for(gid)
    assert code
    post, _, err = study_groups.post_message(gid, _uid(owner), "hello sab")
    assert err is None and post
    assert study_groups.toggle_reaction(gid, _uid(member), post["id"], "👍")
    assert study_groups.report_post(gid, _uid(member), post["id"], "spam")
    assert study_groups.pin_post(gid, _uid(owner), post["id"])
    assert study_groups.create_poll(gid, _uid(owner), "Kal test?",
                                    ["Haan", "Nahi"])
    poll_id = study_groups.list_polls(gid, _uid(owner))[0]["id"]
    assert study_groups.vote_poll(gid, poll_id, _uid(member), 0)
    assert study_groups.add_task(gid, _uid(owner), "Homework")
    study_groups.touch_presence(gid, _uid(owner))
    assert study_groups.touch_typing(gid, _uid(owner))
    before = _counts(gid)
    assert all(v >= 1 for v in before.values()), before
    ok, err = study_groups.delete_group(gid, _uid(owner))
    assert ok is True and err is None
    after = _counts(gid)
    assert all(v == 0 for v in after.values()), after
    late = _signup(app, "Cleanup Late", "9899999990")
    group, err = study_groups.join_by_invite(_uid(late), code)
    assert group is None and err
    # Pending number adding later must not resurrect the deleted group.
    pending = _signup(app, "Cleanup Pending")
    pending.post("/groups/phone", data={"phone": "9888888889"})
    assert gid not in {
        g["id"] for g in study_groups.list_groups_for(_uid(pending))}


def test_ai_mute_housekeeping_on_closed_group_post_still_refused(app):
    owner = _signup(app, "Mute Closed Owner", "9812121213")
    member = _signup(app, "Mute Closed Member", "9813131314")
    owner.post("/groups/create", data={
        "name": "Mute Closed", "member_phones": "9813131314"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    ok, err = study_groups.set_ai_muted(gid, _uid(owner), True)
    assert ok is True and err is None
    # Muted: clear maths gets no Ganitra reply, message itself stored.
    post, ganitra, err = study_groups.post_message(
        gid, _uid(member), "@Ganitra 2+2 kitna hota hai?")
    assert err is None and post and ganitra == []
    ok, err = study_groups.close_group(gid, _uid(owner))
    assert ok is True and err is None
    # Admin housekeeping stays allowed when closed; posting does not.
    ok, err = study_groups.set_ai_muted(gid, _uid(owner), False)
    assert ok is True and err is None
    post, ganitra, err = study_groups.post_message(
        gid, _uid(member), "@Ganitra 3+3 kitna hota hai?")
    assert post is None and ganitra == [] and err
    ok, err = study_groups.set_ai_muted(gid, _uid(member), True)
    assert ok is False and err
