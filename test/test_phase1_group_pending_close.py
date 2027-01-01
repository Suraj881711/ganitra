"""Phase 1 regression: pending-phone auto-join + admin close.

Drafted by Groq (development workforce), checked/corrected by Muse:
create_app() no args, per-user clients, members keyed by id, /post route,
list_posts, invite_code_for(group_id), close/add return (ok, error).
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


def test_pending_phone_auto_joins_on_number_add(app):
    owner = _signup(app, "Pending Owner")
    owner.post("/groups/phone", data={"phone": "9811111111"})
    owner.post("/groups/create", data={
        "name": "Pending Group", "member_phones": "9822222222"})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    assert {m["id"] for m in study_groups.list_members(group_id)} == {
        _uid(owner)}
    friend = _signup(app, "Pending Friend")
    friend.post("/groups/phone", data={"phone": "9822222222"})
    assert {m["id"] for m in study_groups.list_members(group_id)} == {
        _uid(owner), _uid(friend)}
    assert friend.get(f"/groups/{group_id}").status_code == 200
    friend.post(f"/groups/{group_id}/post",
                data={"text": "PENDING_JOINED_MSG"})
    assert "PENDING_JOINED_MSG" in [
        p["body"] for p in study_groups.list_posts(group_id)]


def test_admin_close_blocks_post_and_add(app):
    owner = _signup(app, "Close Owner")
    member = _signup(app, "Close Member")
    owner.post("/groups/phone", data={"phone": "9833333333"})
    owner.post("/groups/create", data={
        "name": "Close Group", "member_phones": "9899999999"})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    member.post("/groups/phone", data={"phone": "9844444444"})
    member.post("/groups/join",
                data={"code": study_groups.invite_code_for(group_id)})
    assert study_groups.is_member(group_id, _uid(member))
    ok, _ = study_groups.close_group(group_id, _uid(member))
    assert ok is False
    ok, _ = study_groups.close_group(group_id, _uid(owner))
    assert ok is True
    ok, _ = study_groups.close_group(group_id, _uid(owner))
    assert ok is False
    before = len(study_groups.list_posts(group_id))
    post, _, error = study_groups.post_message(
        group_id, _uid(owner), "AFTER_CLOSE_MSG")
    assert post is None and error
    assert len(study_groups.list_posts(group_id)) == before
    ok, _ = study_groups.add_member(group_id, _uid(owner), "9855555555")
    assert ok is False
