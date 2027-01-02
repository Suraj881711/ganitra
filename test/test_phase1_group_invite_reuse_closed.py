"""Phase 1 regression: invite-code reuse + closed-group refusal.

Drafted by Groq (development workforce), corrected by Muse to
module-level calls and the established fixture/signup pattern.
Invite code is a reusable group link by design (not single-use);
a closed group must refuse both invite joins and new posts.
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
    owner = _signup(app, "Reuse Owner", "9875555555")
    member = _signup(app, "Reuse Member", "9876666666")
    owner.post("/groups/create", data={
        "name": "Reuse Group", "member_phones": "9876666666"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return gid, owner, member


def test_invite_code_reusable_and_rejoin_idempotent(app, group):
    gid, owner, member = group
    code = study_groups.invite_code_for(gid)
    assert code and study_groups.invite_code_for(gid) == code
    joiner1 = _signup(app, "Reuse Joiner One", "9877777777")
    joiner2 = _signup(app, "Reuse Joiner Two", "9878888888")
    joined, err = study_groups.join_by_invite(_uid(joiner1), code)
    assert err is None and joined["id"] == gid
    joined, err = study_groups.join_by_invite(_uid(joiner2), code)
    assert err is None and joined["id"] == gid
    ids = [m["id"] for m in study_groups.list_members(gid)]
    assert sorted(ids) == sorted(
        [_uid(owner), _uid(member), _uid(joiner1), _uid(joiner2)])
    # Existing member re-joining with same code: no duplicate, no error.
    joined, err = study_groups.join_by_invite(_uid(joiner1), code)
    assert err is None and joined["id"] == gid
    ids_after = [m["id"] for m in study_groups.list_members(gid)]
    assert ids_after.count(_uid(joiner1)) == 1
    assert len(ids_after) == 4


def test_closed_group_refuses_invite_join_and_post(app, group):
    gid, owner, member = group
    code = study_groups.invite_code_for(gid)
    ok, err = study_groups.close_group(gid, _uid(owner))
    assert ok is True and err is None
    late = _signup(app, "Reuse Late", "9879999999")
    joined, err = study_groups.join_by_invite(_uid(late), code)
    assert joined is None and err
    assert not study_groups.is_member(gid, _uid(late))
    post, ganitra, err = study_groups.post_message(
        gid, _uid(member), "band group me message")
    assert post is None and ganitra == [] and err
    assert study_groups.list_posts(gid) == []
