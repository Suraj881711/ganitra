"""Phase 1 regression: full-group cap refusals.

Drafted by Groq (development workforce), corrected/condensed by
Muse to module-level calls and the established fixture pattern.
MAX_MEMBERS is monkeypatched down to 2 so the cap paths
(create over cap, invite join into full group, admin add into
full group) run without creating 31 accounts. An existing
member re-joining a full group must still succeed.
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
    monkeypatch.setattr(study_groups, "MAX_MEMBERS", 2)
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
def full_group(app):
    owner = _signup(app, "Full Owner", "9871111111")
    member = _signup(app, "Full Member", "9872222222")
    owner.post("/groups/create", data={
        "name": "Full Group", "member_phones": "9872222222"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    assert len(study_groups.list_members(gid)) == 2
    return gid, owner, member


def test_create_over_cap_refused(app, full_group):
    gid, owner, member = full_group
    outsider = _signup(app, "Full Outsider", "9873333333")
    group, failures, err = study_groups.create_group(
        _uid(owner), "Too Big", ["9872222222", "9873333333"])
    assert group is None and err
    assert len(study_groups.list_groups_for(_uid(owner))) == 1


def test_full_group_refuses_invite_join_and_admin_add(app, full_group):
    gid, owner, member = full_group
    outsider = _signup(app, "Full Late", "9874444444")
    code = study_groups.invite_code_for(gid)
    joined, err = study_groups.join_by_invite(_uid(outsider), code)
    assert joined is None and err
    assert not study_groups.is_member(gid, _uid(outsider))
    ok, err = study_groups.add_member(gid, _uid(owner), "9874444444")
    assert ok is False and err
    assert len(study_groups.list_members(gid)) == 2
    # Existing member re-joining the full group is still fine.
    joined, err = study_groups.join_by_invite(_uid(member), code)
    assert err is None and joined["id"] == gid
    assert len(study_groups.list_members(gid)) == 2
