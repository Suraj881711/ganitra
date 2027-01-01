"""Phase 1 regression: typing indicator, AI-mute, admin rename/delete.

Plan reviewed with Groq (development workforce); group-level admin
AI-mute chosen by Muse per 31 Dec Phase 1 spec. Checked against
app.py group routes / groups.py at main b042d33.
"""
import pytest
import groups as study_groups

@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "ganitra.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    for key in ["GANITRA_GEMINI_API_KEY", "GANITRA_GROQ_API_KEY", "GANITRA_OPENROUTER_API_KEY"]:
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
        "email": f"{username}@example.test", "class": "8",
        "board": "CBSE", "password": "group-page-auth-test",
        "confirm": "group-page-auth-test"}, follow_redirects=False)
    assert resp.status_code == 302
    client.post("/groups/phone", data={"phone": phone})
    return client

def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]

@pytest.fixture
def group_and_clients(app):
    owner = _signup(app, "Group Owner", "9800000000")
    member = _signup(app, "Group Member", "9811111111")
    owner.post("/groups/create",
               data={"name": "Private Maths Group", "member_phones": "9811111111"})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return group_id, owner, member

def test_typing_indicator_member_only(app, group_and_clients):
    group_id, owner, member = group_and_clients
    assert member.post(f"/groups/{group_id}/typing").status_code == 200
    data = owner.get(f"/groups/{group_id}/typing").get_json()
    assert "Group Member" in data["typing"]
    # viewer does not see own typing
    assert "Group Member" not in member.get(f"/groups/{group_id}/typing").get_json()["typing"]
    outsider = _signup(app, "Third User", "9822222222")
    assert outsider.get(f"/groups/{group_id}/typing").status_code == 403
    assert outsider.post(f"/groups/{group_id}/typing").status_code == 403
    page = owner.get(f"/groups/{group_id}")
    assert b'id="gs-typing"' in page.data

def test_admin_rename_and_non_admin_blocked(app, group_and_clients):
    group_id, owner, member = group_and_clients
    member.post(f"/groups/{group_id}/rename", data={"name": "Hacked Name"})
    assert study_groups.get_group(group_id)["name"] == "Private Maths Group"
    resp = owner.post(f"/groups/{group_id}/rename", data={"name": "Class 8 Maths"})
    assert resp.status_code == 200
    assert study_groups.get_group(group_id)["name"] == "Class 8 Maths"
    owner.post(f"/groups/{group_id}/rename", data={"name": "   "})
    assert study_groups.get_group(group_id)["name"] == "Class 8 Maths"

def test_ai_mute_silences_ganitra_and_unmute_restores(app, group_and_clients):
    group_id, owner, member = group_and_clients
    # non-admin cannot mute
    member.post(f"/groups/{group_id}/ai_mute", data={"muted": "1"})
    assert not study_groups.get_group(group_id)["ai_muted"]
    owner.post(f"/groups/{group_id}/ai_mute", data={"muted": "1"})
    assert study_groups.get_group(group_id)["ai_muted"] == 1
    before = len(study_groups.list_posts(group_id))
    post, ganitra, error = study_groups.post_message(
        group_id, _uid(member), "@Ganitra 2+3 kitna hota hai?")
    assert error is None and post is not None
    assert ganitra == []
    posts = study_groups.list_posts(group_id)
    assert len(posts) == before + 1
    assert all(p["author_id"] is not None for p in posts)
    owner.post(f"/groups/{group_id}/ai_mute", data={"muted": "0"})
    assert study_groups.get_group(group_id)["ai_muted"] == 0
    post, ganitra, error = study_groups.post_message(
        group_id, _uid(member), "@Ganitra 2+3 kitna hota hai?")
    assert error is None
    assert len(ganitra) >= 1

def test_admin_delete_group_and_non_admin_blocked(app, group_and_clients):
    group_id, owner, member = group_and_clients
    member.post(f"/groups/{group_id}/delete")
    assert study_groups.get_group(group_id) is not None
    resp = owner.post(f"/groups/{group_id}/delete")
    assert resp.status_code == 302
    assert study_groups.get_group(group_id) is None
    assert study_groups.list_groups_for(_uid(owner)) == []
    page = member.get(f"/groups/{group_id}")
    assert b'id="gs-msg"' not in page.data
