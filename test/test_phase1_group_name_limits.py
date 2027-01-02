"""Phase 1: group name limits on create + rename.

Drafted by Groq (development workforce), corrected by Muse
(phone route, rename/create signatures, module calls not HTTP).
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


@pytest.fixture
def group(app):
    owner = _signup(app, "Name Owner", "9811111111")
    _signup(app, "Name Member", "9822222222")
    owner.post("/groups/create", data={
        "name": "Original Name", "member_phones": "9822222222"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return gid, owner


def _name(owner):
    return study_groups.list_groups_for(_uid(owner))[0]["name"]


def test_rename_empty_whitespace_none_refused(app, group):
    gid, owner = group
    for bad in ("", "   ", None):
        ok, err = study_groups.rename_group(gid, _uid(owner), bad)
        assert ok is False and err
        assert _name(owner) == "Original Name"


def test_rename_long_name_truncated_and_stripped(app, group):
    gid, owner = group
    ok, err = study_groups.rename_group(
        gid, _uid(owner), "  " + "X" * 100 + "  ")
    assert ok is True and err is None
    assert _name(owner) == "X" * study_groups.MAX_NAME_CHARS


def test_rename_nonexistent_group_refused(app, group):
    gid, owner = group
    ok, err = study_groups.rename_group(999999, _uid(owner), "New Name")
    assert ok is False and err
    assert _name(owner) == "Original Name"


def test_create_empty_name_refused(app, group):
    gid, owner = group
    created, failures, err = study_groups.create_group(
        _uid(owner), "   ", ["9822222222"])
    assert created is None and err
    assert len(study_groups.list_groups_for(_uid(owner))) == 1


def test_create_long_name_truncated(app, group):
    gid, owner = group
    created, failures, err = study_groups.create_group(
        _uid(owner), "Y" * 100, ["9822222222"])
    assert err is None and created is not None
    assert created["name"] == "Y" * study_groups.MAX_NAME_CHARS
