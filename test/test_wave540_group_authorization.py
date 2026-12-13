"""Group Study authorization regression tests.

These tests prove group membership is enforced in the data layer,
not merely by hiding buttons in the UI. They cover private group
page responses, polls, tasks, pins, and presence.
"""
import pytest

import groups as study_groups


@pytest.fixture()
def group_world(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "groups-auth.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app

    app = create_app()
    app.config["TESTING"] = True

    def signup(name, phone):
        client = app.test_client()
        username = name.lower().replace(" ", ".")
        response = client.post("/signup", data={
            "name": name, "username": username,
            "email": username + "@example.test",
            "class": "8", "board": "CBSE", "goal": "Doctor",
            "hobby": "Cricket", "favourite": "Pizza",
            "password": "test-pass-auth", "confirm": "test-pass-auth",
        })
        assert response.status_code == 302
        response = client.post("/groups/phone", data={"phone": phone})
        assert response.status_code == 200
        with client.session_transaction() as session:
            user_id = session["user_id"]
        return client, user_id

    admin, admin_id = signup("Group Admin", "9800000001")
    member, member_id = signup("Group Member", "9800000002")
    outsider, outsider_id = signup("Group Outsider", "9800000003")
    created, failures, error = study_groups.create_group(
        admin_id, "Private Algebra Room", ["9800000002"])
    assert created and not error, (failures, error)
    group_id = created["id"]
    return {
        "app": app, "admin": admin, "member": member,
        "outsider": outsider, "admin_id": admin_id,
        "member_id": member_id, "outsider_id": outsider_id,
        "group_id": group_id,
    }


def test_polls_tasks_and_presence_require_membership(group_world):
    w = group_world
    gid, outsider = w["group_id"], w["outsider_id"]
    assert study_groups.create_poll(
        gid, outsider, "Secret poll?", ["Yes", "No"]) is False
    assert study_groups.add_task(gid, outsider, "Steal task") is False
    assert study_groups.touch_presence(gid, outsider) == 0
    assert study_groups.create_poll(
        gid, w["member_id"], "Member poll?", ["Yes", "No"]) is True
    poll = study_groups.list_polls(gid)[0]
    assert study_groups.vote_poll(poll["id"], outsider, 0) is False
    assert study_groups.vote_poll(poll["id"], w["member_id"], 2) is False
    assert study_groups.vote_poll(poll["id"], w["member_id"], 1) is True


def test_task_completion_is_scoped_to_task_group_members(group_world):
    w = group_world
    gid = w["group_id"]
    assert study_groups.add_task(gid, w["member_id"], "Solve algebra") is True
    task = study_groups.list_tasks(gid)[0]
    assert study_groups.done_task(task["id"], w["outsider_id"]) is False
    assert study_groups.done_task(task["id"], w["member_id"]) is True
    assert study_groups.list_tasks(gid)[0]["done_by"] == w["member_id"]
    assert study_groups.done_task(999999, w["member_id"]) is False


def test_pinning_requires_admin_membership_and_group_post(group_world):
    w = group_world
    gid = w["group_id"]
    post, _answers, error = study_groups.post_message(
        gid, w["member_id"], "private group marker 7419")
    assert error is None and post
    assert study_groups.pin_post(gid, w["outsider_id"], post["id"]) is False
    assert study_groups.pin_post(gid, w["member_id"], post["id"]) is False
    assert study_groups.pin_post(gid, w["admin_id"], 999999) is False
    assert study_groups.pin_post(gid, w["admin_id"], post["id"]) is True


def test_nonmember_post_response_never_renders_private_group_content(
        group_world):
    w = group_world
    gid = w["group_id"]
    post, _answers, error = study_groups.post_message(
        gid, w["member_id"], "private group marker 7419")
    assert error is None and post
    response = w["outsider"].post(
        f"/groups/{gid}/post", data={"text": "unauthorised post"})
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "private group marker 7419" not in body
    assert "Private Algebra Room" not in body
    assert not any(p["body"] == "unauthorised post"
                   for p in study_groups.list_posts(gid))

def test_closed_group_rejects_all_new_activity(group_world):
    w = group_world
    gid, member_id, admin_id = (
        w["group_id"], w["member_id"], w["admin_id"])
    post, _answers, error = study_groups.post_message(
        gid, member_id, "before close")
    assert error is None and post
    assert study_groups.create_poll(
        gid, member_id, "Before close?", ["Yes", "No"]) is True
    poll = study_groups.list_polls(gid)[0]
    assert study_groups.add_task(gid, member_id, "Before close") is True
    task = study_groups.list_tasks(gid)[0]
    assert study_groups.close_group(gid, admin_id) == (True, None)
    assert study_groups.touch_presence(gid, member_id) == 0
    assert study_groups.pin_post(gid, admin_id, post["id"]) is False
    assert study_groups.create_poll(
        gid, member_id, "After close?", ["Yes", "No"]) is False
    assert study_groups.vote_poll(poll["id"], member_id, 0) is False
    assert study_groups.add_task(gid, member_id, "After close") is False
    assert study_groups.done_task(task["id"], member_id) is False
