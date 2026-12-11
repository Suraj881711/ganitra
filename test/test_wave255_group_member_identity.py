"""Regression tests for named, phone-based Group Study members.

Member names must survive group creation and pending invitations.
When a pending invitee adds the same phone to a Ganitra account,
the invitation is converted into a real membership without losing
the name supplied by the admin.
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


def _signup(app, username):
    client = app.test_client()
    response = client.post("/signup", data={
        "name": username.title(),
        "username": username,
        "email": username + "@example.com",
        "password": "test-password-255",
        "confirm": "test-password-255",
        "class": "8",
        "board": "CBSE",
    })
    assert response.status_code == 302
    with client.session_transaction() as session:
        return client, session["user_id"]


def test_group_creation_persists_registered_and_pending_member_names(app):
    admin, admin_id = _signup(app, "admin255")
    member, member_id = _signup(app, "member255")
    _pending, _pending_id = _signup(app, "pending255")

    assert study_groups.set_phone(admin_id, "9800000255")[1] is None
    assert study_groups.set_phone(member_id, "9811111255")[1] is None

    group, failures, error = study_groups.create_group(
        admin_id, "Named Circle",
        ["9811111255", "9822222255"],
        member_details=[
            {"name": "Rohan Sharma", "phone": "9811111255"},
            {"name": "Priya Verma", "phone": "9822222255"},
        ],
    )

    assert error is None
    assert failures == []
    assert group is not None
    members = study_groups.list_members(group["id"])
    assert [m["name"] for m in members] == [
        "Admin255", "Rohan Sharma"
    ]
    pending = study_groups.list_pending_members(group["id"])
    assert pending == [{
        "phone": "9822222255",
        "display_name": "Priya Verma",
    }]
    assert study_groups.list_groups_for(admin_id)[0]["member_count"] == 3


def test_pending_invite_joins_when_student_adds_the_same_phone(app):
    _admin, admin_id = _signup(app, "adminjoin255")
    _student, student_id = _signup(app, "studentjoin255")
    assert study_groups.set_phone(admin_id, "9800000256")[1] is None

    group, failures, error = study_groups.create_group(
        admin_id, "Pending Circle", ["9833333256"],
        member_details=[
            {"name": "Aarav Patel", "phone": "9833333256"}
        ],
    )
    assert error is None and failures == []
    assert len(study_groups.list_pending_members(group["id"])) == 1

    assert study_groups.set_phone(student_id, "9833333256")[1] is None
    assert study_groups.list_pending_members(group["id"]) == []
    members = study_groups.list_members(group["id"])
    assert any(m["name"] == "Aarav Patel" for m in members)
    assert study_groups.is_member(group["id"], student_id)


def test_admin_can_add_and_remove_a_named_pending_invite(app):
    _admin, admin_id = _signup(app, "adminmanage255")
    _member, member_id = _signup(app, "membermanage255")
    assert study_groups.set_phone(admin_id, "9800000257")[1] is None
    assert study_groups.set_phone(member_id, "9811111257")[1] is None
    group, _failures, error = study_groups.create_group(
        admin_id, "Manage Circle", ["9811111257"]
    )
    assert error is None

    ok, error = study_groups.add_member(
        group["id"], admin_id, "9844444257", "Meera Singh"
    )
    assert ok and error is None
    assert study_groups.list_pending_members(group["id"]) == [{
        "phone": "9844444257",
        "display_name": "Meera Singh",
    }]

    ok, error = study_groups.remove_pending_member(
        group["id"], admin_id, "9844444257"
    )
    assert ok and error is None
    assert study_groups.list_pending_members(group["id"]) == []


def test_legacy_phone_only_add_uses_registered_account_name(app):
    _admin, admin_id = _signup(app, "adminlegacy255")
    _member, member_id = _signup(app, "memberlegacy255")
    assert study_groups.set_phone(admin_id, "9800000258")[1] is None
    assert study_groups.set_phone(member_id, "9855555258")[1] is None
    group, _failures, error = study_groups.create_group(
        admin_id, "Legacy Circle", ["9866666258"]
    )
    assert error is None

    ok, error = study_groups.add_member(
        group["id"], admin_id, "9855555258"
    )
    assert ok and error is None
    assert any(
        row["name"] == "Memberlegacy255"
        for row in study_groups.list_members(group["id"])
    )
