"""Phase 1: admin guards for AI-mute / close / delete.

Drafted by Groq (development workforce), corrected by Muse
(per-user clients, session uid, positional args, error truthiness,
closed_at field instead of invented closed/deleted flags).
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


def _signup(app, name, phone):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    resp = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test", "class": "8", "board": "CBSE",
        "password": "group-page-auth-test", "confirm": "group-page-auth-test",
    }, follow_redirects=False)
    assert resp.status_code == 302
    client.post("/groups/phone", data={"phone": phone})
    return client


def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]


@pytest.fixture
def group(app):
    owner = _signup(app, "Guard Owner", "9811111111")
    member = _signup(app, "Guard Member", "9822222222")
    outsider = _signup(app, "Guard Outsider", "9833333333")
    owner.post("/groups/create", data={
        "name": "Admin Guard", "member_phones": "9822222222"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return gid, owner, member, outsider


def test_non_admin_member_cannot_mute_close_delete(app, group):
    gid, owner, member, outsider = group
    uid = _uid(member)
    for ok, err in (study_groups.set_ai_muted(gid, uid, True),
                    study_groups.close_group(gid, uid),
                    study_groups.delete_group(gid, uid)):
        assert ok is False and err
    row = study_groups.get_group(gid)
    assert row is not None and not row["closed_at"]
    assert study_groups.is_member(gid, uid)
    assert study_groups.is_member(gid, _uid(owner))


def test_outsider_cannot_mute_close_delete(app, group):
    gid, owner, member, outsider = group
    uid = _uid(outsider)
    for ok, err in (study_groups.set_ai_muted(gid, uid, True),
                    study_groups.close_group(gid, uid),
                    study_groups.delete_group(gid, uid)):
        assert ok is False and err
    row = study_groups.get_group(gid)
    assert row is not None and not row["closed_at"]


def test_nonexistent_group_mute_close_delete_refused(app, group):
    gid, owner, member, outsider = group
    uid = _uid(owner)
    for ok, err in (study_groups.set_ai_muted(999999, uid, True),
                    study_groups.close_group(999999, uid),
                    study_groups.delete_group(999999, uid)):
        assert ok is False and err
    assert study_groups.get_group(gid) is not None


def test_admin_close_twice_refused_then_delete_closed_ok(app, group):
    gid, owner, member, outsider = group
    uid = _uid(owner)
    ok, err = study_groups.close_group(gid, uid)
    assert ok is True and err is None
    assert study_groups.get_group(gid)["closed_at"]
    ok, err = study_groups.close_group(gid, uid)
    assert ok is False and err
    ok, err = study_groups.delete_group(gid, uid)
    assert ok is True and err is None
    assert study_groups.get_group(gid) is None
    assert study_groups.list_groups_for(uid) == []
    assert study_groups.list_groups_for(_uid(member)) == []
