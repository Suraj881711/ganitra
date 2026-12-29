"""Regression coverage for the user-reported Ganitra bugs."""
from pathlib import Path

import pytest

import accounts
import groups
import progress
import saved_questions


@pytest.fixture()
def app_env(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "ganitra-test.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mpl"))
    monkeypatch.delenv("GANITRA_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_GROQ_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_OPENROUTER_API_KEY", raising=False)
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    return app


def _user(username, email, display_name=None):
    uid, problem = accounts.create_user(
        username, "8", "CBSE", 8, "ganitra-test-pass",
        "", "", "", display_name=display_name or username, email=email)
    assert problem is None
    return uid


def _login_session(client, user_id):
    with client.session_transaction() as sess:
        sess["user_id"] = user_id
        sess["user_name"] = "Student"
        sess["saathi_name"] = "Student"


def test_username_and_email_are_unique_case_insensitively(app_env):
    first = _user("Suraj8817", "suraj@example.test", "Suraj Dhakad")
    uid, problem = accounts.create_user(
        "suraj8817", "8", "CBSE", 8, "another-pass",
        "", "", "", display_name="Another Name",
        email="other@example.test")
    assert uid is None
    assert problem == "exists"
    uid, problem = accounts.create_user(
        "another-user", "8", "CBSE", 8, "another-pass",
        "", "", "", display_name="Another Name",
        email="SURAJ@example.test")
    assert uid is None
    assert problem == "exists"
    assert accounts.get_user("SURAJ8817")["id"] == first


def test_login_accepts_email_and_direct_login_route_redirects(app_env):
    uid = _user("student-login", "student@example.test", "Student Name")
    client = app_env.test_client()
    response = client.get("/login")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/?mode=login")

    response = client.post("/login", data={
        "name": "  STUDENT@example.test  ",
        "password": "ganitra-test-pass",
    })
    assert response.status_code == 302
    with client.session_transaction() as sess:
        assert sess["user_id"] == uid

    response = client.get("/logout")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/?mode=login")


def test_pending_invite_counts_as_member_and_converts_on_signup(app_env):
    admin_id = _user("group-admin", "admin@example.test")
    assert groups.set_phone(admin_id, "9811111111")[1] is None
    group, failures, error = groups.create_group(
        admin_id, "Pending group", ["9822222222"])
    assert error is None
    assert not failures
    listed = groups.list_groups_for(admin_id)
    assert listed[0]["member_count"] == 2
    members = groups.list_members(group["id"])
    assert len(members) == 2
    assert any(m.get("pending") for m in members)

    invited_id = _user("invited-student", "invited@example.test")
    assert groups.set_phone(invited_id, "9822222222")[1] is None
    assert groups.is_member(group["id"], invited_id)
    assert groups.list_groups_for(admin_id)[0]["member_count"] == 2
    assert len(groups.list_members(group["id"])) == 2
    assert not any(m.get("pending") for m in groups.list_members(group["id"]))


def test_invite_code_join_group_rename_and_delete_routes(app_env):
    admin_id = _user("invite-admin", "invite-admin@example.test")
    joiner_id = _user("invite-joiner", "invite-joiner@example.test")
    assert groups.set_phone(admin_id, "9833333333")[1] is None
    assert groups.set_phone(joiner_id, "9844444444")[1] is None
    group, _failures, error = groups.create_group(
        admin_id, "Invite group", ["9844444444"])
    assert error is None
    code = groups.invite_code_for(group["id"])

    new_id = _user("invite-new", "invite-new@example.test")
    assert groups.set_phone(new_id, "9855555555")[1] is None
    client = app_env.test_client()
    _login_session(client, new_id)
    response = client.post("/groups/join", data={"code": code})
    assert response.status_code == 302
    assert groups.is_member(group["id"], new_id)

    assert groups.rename_group(group["id"], admin_id, "Renamed Maths") == (True, None)
    assert groups.get_group(group["id"])["name"] == "Renamed Maths"
    assert groups.delete_group(group["id"], admin_id) == (True, None)
    assert groups.get_group(group["id"]) is None


def test_saved_question_api_and_saved_page_are_account_scoped(app_env):
    uid = _user("saved-student", "saved@example.test")
    client = app_env.test_client()
    _login_session(client, uid)
    response = client.post("/api/saved-questions", json={
        "question": "Solve x + 2 = 5",
        "answer": "x = 3",
        "topic": "Algebra",
    })
    assert response.status_code == 200
    assert response.get_json()["ok"] is True
    page = client.get("/saved").get_data(as_text=True)
    assert "Solve x + 2 = 5" in page
    assert "x = 3" in page

    other_id = _user("other-saved", "other-saved@example.test")
    assert saved_questions.list_saved_questions(other_id) == []
    assert len(saved_questions.list_saved_questions(uid)) == 1


def test_profile_uses_display_name_without_changing_login_username(app_env):
    uid = _user("profile-login", "profile@example.test", "Real Student Name")
    client = app_env.test_client()
    _login_session(client, uid)
    page = client.get("/").get_data(as_text=True)
    assert 'class="menu-name">Real Student Name</span>' in page
    assert accounts.update_display_name(uid, "Updated Student Name") is True
    row = accounts.get_user_by_id(uid)
    assert row["name"] == "profile-login"
    assert row["display_name"] == "Updated Student Name"


def test_progress_pairs_each_question_with_one_answer(app_env):
    messages = []
    for number in range(10):
        question = f"What is {number} + 1?"
        messages.append({"role": "user", "text": question})
        messages.append({
            "role": "bot",
            "data": {"result": {"answer": str(number + 1)}},
        })
    asked, answered = progress._thread_counts(messages)
    assert asked == 10
    assert answered == 10


def test_group_and_menu_regression_controls_are_present():
    root = Path(__file__).resolve().parents[1]
    group_html = (root / "templates" / "group.html").read_text(encoding="utf-8")
    groups_html = (root / "templates" / "groups.html").read_text(encoding="utf-8")
    menu_html = (root / "templates" / "_menu.html").read_text(encoding="utf-8")
    index_html = (root / "templates" / "index.html").read_text(encoding="utf-8")

    assert ".gs-layout>main" in group_html
    assert ".gs-composer{position:sticky!important" in group_html
    assert "Pakka group chhodna hai?" in group_html
    assert 'action="/groups/{{ group.id }}/rename"' in group_html
    assert 'action="/groups/{{ group.id }}/delete"' in group_html
    assert 'name="code"' in groups_html
    assert 'localStorage.getItem("ganitra-open-tabs-v2")' in menu_html
    assert 'window.localStorage.setItem(TABS_KEY' in index_html
    assert "Loading chats..." in menu_html
