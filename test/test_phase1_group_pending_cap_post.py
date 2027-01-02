"""Phase 1: pending phones reserve seats; empty/long post limits.

Drafted by Groq (development workforce), corrected by Muse.
Bug: create_group counted pending phones toward MAX_MEMBERS but
add_member/join_by_invite did not, so a pending auto-join could
push the group past the cap.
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
    monkeypatch.setattr(study_groups, "MAX_MEMBERS", 3)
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
def full_group(app):
    # Owner + member + 1 pending phone = 3 = MAX_MEMBERS (patched).
    owner = _signup(app, "Cap Owner", "9811111111")
    member = _signup(app, "Cap Member", "9822222222")
    owner.post("/groups/create", data={
        "name": "Cap Group", "member_phones": "9822222222, 9833333333"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    assert len(study_groups.list_members(gid)) == 2
    return gid, owner, member


def test_pending_seat_blocks_admin_add_and_invite(app, full_group):
    gid, owner, member = full_group
    extra = _signup(app, "Cap Extra", "9844444444")
    ok, err = study_groups.add_member(gid, _uid(owner), "9844444444")
    assert ok is False and err
    joined, err = study_groups.join_by_invite(
        _uid(extra), study_groups.invite_code_for(gid))
    assert joined is None and err
    assert not study_groups.is_member(gid, _uid(extra))
    # Pending dost number add karte hi apni reserved seat par join.
    pending = _signup(app, "Cap Pending")
    pending.post("/groups/phone", data={"phone": "9833333333"})
    assert study_groups.is_member(gid, _uid(pending))
    assert len(study_groups.list_members(gid)) == 3


def test_empty_and_long_post_limits(app, full_group):
    gid, owner, member = full_group
    for bad in ("", "   ", None):
        post, ganitra, err = study_groups.post_message(gid, _uid(member), bad)
        assert post is None and ganitra == [] and err
    assert study_groups.list_posts(gid) == []
    post, ganitra, err = study_groups.post_message(
        gid, _uid(member), "a" * 1500)
    assert err is None and post is not None
    assert len(post["body"]) == study_groups.MAX_POST_CHARS
