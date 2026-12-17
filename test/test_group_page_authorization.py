"""Regression coverage for the Group Study page authorization choke point.

A route may call _group_page after a failed POST action. That helper must
re-check membership before loading posts, members, invite codes or presence;
route-level checks alone are not sufficient.
"""
import pytest

import groups as study_groups


@pytest.fixture()
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    monkeypatch.delenv("GANITRA_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_GROQ_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_OPENROUTER_API_KEY", raising=False)
    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app


def _signup(app, name):
    client = app.test_client()
    response = client.post("/signup", data={
        "name": name, "class": "8", "board": "CBSE",
        "goal": "Doctor", "hobby": "Cricket", "favourite": "Pizza",
        "password": "group-page-auth-test",
    })
    assert response.status_code == 302
    return client


def _uid(client):
    with client.session_transaction() as session:
        return session["user_id"]


@pytest.fixture()
def group_and_clients(app):
    owner = _signup(app, "Group Owner")
    member = _signup(app, "Group Member")
    outsider = _signup(app, "Group Outsider")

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

    # /add calls _group_page even when the add fails. The central guard
    # must stop before any private page data is fetched.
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
