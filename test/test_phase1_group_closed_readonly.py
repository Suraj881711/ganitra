"""Phase 1: closed group is read-only for member activity.

Drafted by Groq (development workforce), corrected by Muse to real
module calls/fixtures. Admin housekeeping (rename/mute/delete) on a
closed group stays allowed; poll/task create/vote/done are refused.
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
    owner = _signup(app, "Closed Owner", "9844444444")
    member = _signup(app, "Closed Member", "9855555555")
    owner.post("/groups/create", data={
        "name": "Closed Readonly", "member_phones": "9855555555"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return gid, owner, member


def test_closed_group_refuses_poll_task_vote_done(app, group):
    gid, owner, member = group
    ouid, muid = _uid(owner), _uid(member)
    assert study_groups.create_poll(gid, ouid, "Best topic?", ["Algebra", "Geometry"])
    poll_id = study_groups.list_polls(gid, ouid)[0]["id"]
    assert study_groups.add_task(gid, ouid, "Revision task")
    task_id = study_groups.list_tasks(gid, ouid)[0]["id"]
    ok, err = study_groups.close_group(gid, ouid)
    assert ok is True and err is None
    assert study_groups.create_poll(gid, muid, "New?", ["X", "Y"]) is False
    assert study_groups.vote_poll(gid, poll_id, muid, 0) is False
    assert study_groups.add_task(gid, muid, "Late task") is False
    assert study_groups.done_task(gid, task_id, muid) is False
    # Nothing changed behind the refusal.
    polls = study_groups.list_polls(gid, ouid)
    assert len(polls) == 1 and polls[0]["votes"] == [0, 0]
    tasks = study_groups.list_tasks(gid, ouid)
    assert len(tasks) == 1 and not tasks[0]["done_by"]


def test_admin_housekeeping_on_closed_group_still_works(app, group):
    gid, owner, member = group
    ouid = _uid(owner)
    ok, err = study_groups.close_group(gid, ouid)
    assert ok is True and err is None
    ok, err = study_groups.rename_group(gid, ouid, "Closed Renamed")
    assert ok is True and err is None
    assert study_groups.get_group(gid)["name"] == "Closed Renamed"
    ok, err = study_groups.set_ai_muted(gid, ouid, True)
    assert ok is True and err is None
    ok, err = study_groups.delete_group(gid, ouid)
    assert ok is True and err is None
    assert study_groups.get_group(gid) is None
