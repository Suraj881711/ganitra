"""Regression coverage for group access, joining and live member counts."""
import pytest

import groups as study_groups


@pytest.fixture()
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    monkeypatch.delenv("GANITRA_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_GROQ_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_OPENROUTER_API_KEY", raising=False)
    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app


def _signup(app, name, class_num="8"):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    response = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test",
        "class": class_num, "board": "CBSE",
        "password": "group-page-auth-test",
        "confirm": "group-page-auth-test",
    })
    assert response.status_code == 302
    return client


def _uid(client):
    with client.session_transaction() as session:
        return session["user_id"]


@pytest.fixture()
def group_and_clients(app):
    owner = _signup(app, "Group Owner", "8")
    member = _signup(app, "Group Member", "10")
    outsider = _signup(app, "Group Outsider", "9")

    owner.post("/groups/phone", data={"phone": "9800000000"})
    member.post("/groups/phone", data={"phone": "9811111111"})
    outsider.post("/groups/phone", data={"phone": "9822222222"})

    created = owner.post("/groups/create", data={
        "name": "Private Maths Group",
        "member_phones": "9811111111",
    })
    assert created.status_code in (200, 302)

    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    post, generated, error = study_groups.post_message(
        group_id, _uid(owner), "PRIVATE_GROUP_POST_MARKER")
    assert error is None
    assert generated == []
    assert post["body"] == "PRIVATE_GROUP_POST_MARKER"
    return group_id, owner, member, outsider


def test_nonmember_post_action_cannot_load_private_group_page(
        group_and_clients, monkeypatch):
    group_id, _owner, _member, outsider = group_and_clients

    def forbidden(*_args, **_kwargs):
        pytest.fail("non-member reached a private group-page data loader")

    for name in (
        "list_members", "list_posts", "invite_code_for",
        "touch_presence", "pinned_post", "list_polls", "list_tasks",
    ):
        monkeypatch.setattr(study_groups, name, forbidden)

    response = outsider.post(f"/groups/{group_id}/add", data={
        "phone": "9833333333",
    })
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "PRIVATE_GROUP_POST_MARKER" not in body
    assert "Private Maths Group" not in body


def test_group_member_can_still_view_group_page(group_and_clients):
    group_id, _owner, member, _outsider = group_and_clients
    response = member.get(f"/groups/{group_id}")
    assert response.status_code == 200
    assert "PRIVATE_GROUP_POST_MARKER" in response.get_data(as_text=True)


def test_join_code_form_and_member_count_update(group_and_clients):
    group_id, owner, _member, outsider = group_and_clients
    initial = study_groups.list_groups_for(_uid(owner))[0]
    assert initial["member_count"] == 2
    assert len(study_groups.list_members(group_id)) == 2

    page = owner.get("/groups")
    html = page.get_data(as_text=True)
    assert "Join with invite code" in html
    assert 'name="code"' in html
    assert "Class" in html and "Board" in html
    assert "CBSE" in html and "8" in html

    code = study_groups.invite_code_for(group_id)
    joined = outsider.post("/groups/join", data={"code": code})
    assert joined.status_code == 302
    assert joined.headers["Location"].endswith(f"/groups/{group_id}")

    after_join = study_groups.list_groups_for(_uid(owner))[0]
    assert after_join["member_count"] == 3
    assert len(study_groups.list_members(group_id)) == 3


def test_member_count_updates_after_admin_add(group_and_clients, app):
    group_id, owner, _member, _outsider = group_and_clients
    fourth = _signup(app, "Group Fourth")
    fourth.post("/groups/phone", data={"phone": "9844444444"})
    response = owner.post(f"/groups/{group_id}/add", data={
        "phone": "9844444444",
    })
    assert response.status_code == 200
    assert study_groups.list_groups_for(_uid(owner))[0]["member_count"] == 3
    assert len(study_groups.list_members(group_id)) == 3


def test_groups_page_displays_class_and_board_fields(app):
    client = _signup(app, "Class Board Viewer", "12")
    response = client.get("/groups")
    html = response.get_data(as_text=True)
    assert "Class" in html and "12" in html
    assert "Board" in html and "CBSE" in html
