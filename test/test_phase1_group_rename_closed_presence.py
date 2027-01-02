"""Phase 1: rename on closed group + presence expiry/privacy.

Closed group = read-only for member activity; admin rename is
housekeeping (like AI-mute/delete) and stays allowed, non-admin rename
refused either way. Presence: non-member touch writes nothing and
returns 0, rows older than 300s do not count, and a removed member's
fresh presence row must not count as online.
"""
import os
import sqlite3
import time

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


def _make(app, owner_name, member_name, ophone, mphone, gname):
    owner = _signup(app, owner_name, ophone)
    member = _signup(app, member_name, mphone)
    owner.post("/groups/create", data={
        "name": gname, "member_phones": mphone})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return owner, member, gid


def test_admin_rename_housekeeping_on_closed_group(app):
    owner, member, gid = _make(app, "Rename Closed Owner",
                               "Rename Closed Member",
                               "9822222223", "9833333334", "Rename Closed")
    ok, err = study_groups.close_group(gid, _uid(owner))
    assert ok is True and err is None
    ok, err = study_groups.rename_group(gid, _uid(owner), "Rename Closed New")
    assert ok is True and err is None
    names = {g["id"]: g["name"]
             for g in study_groups.list_groups_for(_uid(member))}
    assert names[gid] == "Rename Closed New"
    ok, err = study_groups.rename_group(gid, _uid(member), "Member Rename")
    assert ok is False and err
    names = {g["id"]: g["name"]
             for g in study_groups.list_groups_for(_uid(owner))}
    assert names[gid] == "Rename Closed New"


def test_presence_expiry_privacy_and_removed_member(app):
    owner, member, gid = _make(app, "Presence Owner", "Presence Member",
                               "9844444445", "9855555556", "Presence Group")
    outsider = _signup(app, "Presence Outsider", "9866666667")
    assert study_groups.touch_presence(gid, _uid(outsider)) == 0
    assert study_groups.touch_presence(gid, _uid(owner)) == 1
    assert study_groups.touch_presence(gid, _uid(member)) == 2
    conn = sqlite3.connect(os.environ["GANITRA_DB_PATH"])
    try:
        rows = conn.execute(
            "SELECT user_id FROM group_presence WHERE group_id = ?",
            (gid,)).fetchall()
        assert {r[0] for r in rows} == {_uid(owner), _uid(member)}
        # Backdate member beyond the 300s window: only owner counts.
        conn.execute(
            "UPDATE group_presence SET seen_at = ? "
            "WHERE group_id = ? AND user_id = ?",
            (int(time.time()) - 301, gid, _uid(member)))
        conn.commit()
    finally:
        conn.close()
    assert study_groups.touch_presence(gid, _uid(owner)) == 1
    # Fresh again, then removed: must not count as online any more.
    assert study_groups.touch_presence(gid, _uid(member)) == 2
    ok, err = study_groups.remove_member(gid, _uid(owner), _uid(member))
    assert ok is True and err is None
    assert study_groups.touch_presence(gid, _uid(member)) == 0
    assert study_groups.touch_presence(gid, _uid(owner)) == 1
