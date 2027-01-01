"""Phase 1 regression: duplicate phone refusal + admin protection.

Drafted by Groq (development workforce), checked/corrected by Muse:
valid 98xx mobile numbers, _uid(client), single member_phones value.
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


def _signup(app, name):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    resp = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test", "class": "8", "board": "CBSE",
        "password": "group-page-auth-test", "confirm": "group-page-auth-test",
    }, follow_redirects=False)
    assert resp.status_code == 302
    return client


def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]


def _group(app, owner_name, owner_phone, member_name, member_phone):
    owner = _signup(app, owner_name)
    owner.post("/groups/phone", data={"phone": owner_phone})
    member = _signup(app, member_name)
    member.post("/groups/phone", data={"phone": member_phone})
    owner.post("/groups/create", data={
        "name": "Protection Group", "member_phones": member_phone})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return group_id, owner, member


def test_duplicate_phone_refused_for_second_account(app):
    first = _signup(app, "Phone First")
    second = _signup(app, "Phone Second")
    phone, err = study_groups.set_phone(_uid(first), "9861111111")
    assert err is None and phone == "9861111111"
    phone, err = study_groups.set_phone(_uid(second), "9861111111")
    assert phone is None and err
    assert study_groups.get_phone(_uid(first)) == "9861111111"
    assert study_groups.get_phone(_uid(second)) is None


def test_add_existing_member_refused(app):
    group_id, owner, member = _group(
        app, "Dup Owner", "9862222222", "Dup Member", "9863333333")
    before = len(study_groups.list_members(group_id))
    ok, err = study_groups.add_member(group_id, _uid(owner), "9863333333")
    assert ok is False and err
    assert len(study_groups.list_members(group_id)) == before


def test_admin_cannot_be_removed(app):
    group_id, owner, member = _group(
        app, "Keep Owner", "9864444444", "Keep Member", "9865555555")
    ok, err = study_groups.remove_member(
        group_id, _uid(owner), _uid(owner))
    assert ok is False and err
    assert study_groups.is_member(group_id, _uid(owner))


def test_admin_leave_transfers_admin(app):
    group_id, owner, member = _group(
        app, "Leave Owner", "9866666666", "Leave Member", "9867777777")
    assert study_groups.get_group(group_id)["admin_id"] == _uid(owner)
    ok, err = study_groups.leave_group(group_id, _uid(owner))
    assert ok is True and err is None
    assert not study_groups.is_member(group_id, _uid(owner))
    assert study_groups.get_group(group_id)["admin_id"] == _uid(member)
    assert study_groups.is_member(group_id, _uid(member))
