"""Phase 1 regression: invite code, admin remove, leave, join rules.

Drafted by Groq (development workforce), checked/corrected by Muse
against app.py group routes and groups.py at main 7da9a2e.
Remove route returns the group page (200), not a redirect.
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

def _signup(app, name):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    data = {
        "name": name,
        "username": username,
        "email": f"{username}@example.test",
        "class": "8",
        "board": "CBSE",
        "password": "group-page-auth-test",
        "confirm": "group-page-auth-test",
    }
    resp = client.post("/signup", data=data, follow_redirects=False)
    assert resp.status_code == 302
    return client

def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]

@pytest.fixture
def group_and_clients(app):
    owner = _signup(app, "Group Owner")
    owner.post("/groups/phone", data={"phone": "9800000000"})
    member = _signup(app, "Group Member")
    member.post("/groups/phone", data={"phone": "9811111111"})
    owner.post(
        "/groups/create",
        data={"name": "Private Maths Group", "member_phones": "9811111111"},
    )
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return group_id, owner, member

def test_wrong_invite_code_rejected_and_not_joined(app, group_and_clients):
    group_id, owner, member = group_and_clients
    third = _signup(app, "Third User")
    third.post("/groups/phone", data={"phone": "9822222222"})
    third_uid = _uid(third)

    before_members = study_groups.list_members(group_id)
    resp = third.post("/groups/join", data={"code": "WRONGCODE123"})
    assert resp.status_code == 200
    assert not study_groups.is_member(group_id, third_uid)
    after_members = study_groups.list_members(group_id)
    assert len(after_members) == len(before_members)

def test_correct_invite_code_joins_and_member_list_updates(app, group_and_clients):
    group_id, owner, member = group_and_clients
    third = _signup(app, "Third User")
    third.post("/groups/phone", data={"phone": "9822222222"})
    third_uid = _uid(third)

    code = study_groups.invite_code_for(group_id)
    resp = third.post("/groups/join", data={"code": code})
    assert resp.status_code == 302

    assert study_groups.is_member(group_id, third_uid)
    member_ids = [m["id"] for m in study_groups.list_members(group_id)]
    assert third_uid in member_ids
    assert len(member_ids) == 3

def test_admin_can_remove_member_and_removed_member_blocked(app, group_and_clients):
    group_id, owner, member = group_and_clients
    member_id = _uid(member)

    resp = owner.post(f"/groups/{group_id}/remove", data={"user_id": str(member_id)})
    assert resp.status_code == 200
    assert not study_groups.is_member(group_id, member_id)

    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    assert b'id="gs-msg"' not in resp.data

def test_non_admin_cannot_remove_member(app, group_and_clients):
    group_id, owner, member = group_and_clients
    owner_id = _uid(owner)

    resp = member.post(f"/groups/{group_id}/remove", data={"user_id": str(owner_id)})
    assert resp.status_code == 200
    assert study_groups.is_member(group_id, owner_id)

def test_member_can_leave_and_then_blocked(app, group_and_clients):
    group_id, owner, member = group_and_clients
    member_id = _uid(member)

    resp = member.post(f"/groups/{group_id}/leave")
    assert resp.status_code == 302
    assert not study_groups.is_member(group_id, member_id)

    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    assert b'id="gs-msg"' not in resp.data

def test_join_without_phone_rejected(app, group_and_clients):
    group_id, owner, member = group_and_clients
    third = _signup(app, "Third NoPhone")
    third_uid = _uid(third)

    code = study_groups.invite_code_for(group_id)
    resp = third.post("/groups/join", data={"code": code})
    assert resp.status_code == 200
    assert not study_groups.is_member(group_id, third_uid)

def test_leave_form_requires_confirmation(app, group_and_clients):
    """Groq-drafted, Muse-corrected (fixture args, is_member order)."""
    group_id, owner, member = group_and_clients
    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert f'action="/groups/{group_id}/leave"' in html
    assert "onsubmit" in html and "Group chhodna hai" in html
    assert study_groups.is_member(group_id, _uid(member))

def test_members_show_by_name_after_relogin(group_and_clients):
    """Phase 1 acceptance audit gap: members save/show by name after
    refresh/re-login. Groq-drafted, Muse-corrected (no client.username
    attr, no bs4, member <li> also carries admin/phone text)."""
    group_id, owner, member = group_and_clients
    member_id = _uid(member)
    assert member.get("/logout").status_code == 302
    resp = member.post("/login", data={"name": "group.member",
                                        "password": "group-page-auth-test"})
    assert resp.status_code == 302
    assert _uid(member) == member_id
    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert "Group Owner" in html and "Group Member" in html
    assert 'id="gs-msg"' in html
    names = {m["name"] for m in study_groups.list_members(group_id)}
    assert names == {"Group Owner", "Group Member"}

def test_group_page_cream_teal_fixed_composer(group_and_clients):
    """Phase 1 acceptance audit: cream/teal page, fixed composer."""
    group_id, owner, member = group_and_clients
    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True).lower()
    assert "#f7f4ec" in html  # cream page token (wave 234)
    assert "#087f78" in html  # teal token
    assert "body.group-study-page .gs-composer{position:fixed!important" in html
