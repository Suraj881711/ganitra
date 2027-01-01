"""Phase 1 regression: invite-join then immediate post, typing expiry.

Drafted by Groq (development workforce), checked/corrected by Muse.
"""
import pytest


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


import groups as study_groups


def _make_group(owner, phone="9833333333"):
    owner.post("/groups/phone", data={"phone": phone})
    owner.post("/groups/create", data={
        "name": "Invite Typing Group",
        # pending number satisfies the min-2-members rule
        "member_phones": "9899999999"})
    return study_groups.list_groups_for(_uid(owner))[0]["id"]


def test_invite_join_then_immediate_post_keeps_order(app):
    owner = _signup(app, "Invite Owner")
    joiner = _signup(app, "Invite Joiner")
    group_id = _make_group(owner)
    joiner.post("/groups/phone", data={"phone": "9844444444"})
    code = study_groups.invite_code_for(group_id)
    joiner.post("/groups/join", data={"code": code})
    assert {m["id"] for m in study_groups.list_members(group_id)} == {
        _uid(owner), _uid(joiner)}
    joiner.post(f"/groups/{group_id}/post",
                data={"text": "JOINER_FIRST_MSG"})
    owner.post(f"/groups/{group_id}/post",
               data={"text": "OWNER_SECOND_MSG"})
    posts = [p for p in study_groups.list_posts(group_id)
             if p["body"].endswith("_MSG")]
    assert [p["body"] for p in posts] == [
        "JOINER_FIRST_MSG", "OWNER_SECOND_MSG"]
    for client in (owner, joiner):
        resp = client.get(f"/groups/{group_id}")
        assert resp.status_code == 200
        html = resp.get_data(as_text=True)
        assert html.index("JOINER_FIRST_MSG") < html.index(
            "OWNER_SECOND_MSG")


def test_typing_indicator_expiry_and_privacy(app):
    owner = _signup(app, "Typing Owner")
    member = _signup(app, "Typing Member")
    outsider = _signup(app, "Typing Outsider")
    group_id = _make_group(owner, phone="9855555555")
    member.post("/groups/phone", data={"phone": "9866666666"})
    code = study_groups.invite_code_for(group_id)
    member.post("/groups/join", data={"code": code})
    assert study_groups.touch_typing(group_id, _uid(member)) is True
    assert study_groups.typing_users(group_id, _uid(owner)) == [
        "Typing Member"]
    assert study_groups.typing_users(group_id, _uid(member)) == []
    assert study_groups.typing_users(
        group_id, _uid(owner), within_seconds=-1) == []
    assert study_groups.typing_users(group_id, _uid(outsider)) == []
    assert study_groups.touch_typing(group_id, _uid(outsider)) is False
