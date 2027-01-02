"""Phase 1: closed group membership rules.

Closed group is read-only: pending-phone auto-join must NOT add a member
to a closed group (the same number still auto-joins an open group).
Admin remove and member leave stay allowed so people can always exit /
be pruned from a closed group.
"""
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


def test_pending_phone_does_not_auto_join_closed_group(app):
    owner = _signup(app, "Closed Member Owner", "9811111112")
    owner.post("/groups/create", data={
        "name": "ClosedPendingXYZ", "member_phones": "9822222223"})
    owner.post("/groups/create", data={
        "name": "OpenPendingXYZ", "member_phones": "9822222223"})
    groups = {g["name"]: g["id"]
              for g in study_groups.list_groups_for(_uid(owner))}
    closed_id, open_id = groups["ClosedPendingXYZ"], groups["OpenPendingXYZ"]
    ok, err = study_groups.close_group(closed_id, _uid(owner))
    assert ok is True and err is None
    friend = _signup(app, "Closed Pending Friend")
    friend.post("/groups/phone", data={"phone": "9822222223"})
    assert study_groups.is_member(open_id, _uid(friend))
    assert not study_groups.is_member(closed_id, _uid(friend))
    assert closed_id not in {
        g["id"] for g in study_groups.list_groups_for(_uid(friend))}
    page = friend.get(f"/groups/{closed_id}")
    # Non-member gets own groups list + error, never private data.
    assert b"ClosedPendingXYZ" not in page.data


def test_closed_group_remove_and_leave_still_allowed(app):
    owner = _signup(app, "Closed Exit Owner", "9833333334")
    member = _signup(app, "Closed Exit Member", "9844444445")
    leaver = _signup(app, "Closed Exit Leaver", "9855555556")
    owner.post("/groups/create", data={
        "name": "Closed Exit",
        "member_phones": "9844444445, 9855555556"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    assert study_groups.is_member(gid, _uid(member))
    assert study_groups.is_member(gid, _uid(leaver))
    ok, err = study_groups.close_group(gid, _uid(owner))
    assert ok is True and err is None
    ok, err = study_groups.remove_member(gid, _uid(owner), _uid(member))
    assert ok is True and err is None
    assert not study_groups.is_member(gid, _uid(member))
    ok, err = study_groups.leave_group(gid, _uid(leaver))
    assert ok is True and err is None
    assert not study_groups.is_member(gid, _uid(leaver))
    assert study_groups.is_member(gid, _uid(owner))
