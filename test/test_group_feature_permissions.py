"""Group feature authorization regression tests.

These tests pin membership and group-scoping rules for the auxiliary
Group Study features. They use the same throwaway SQLite setup as the
existing Group Study integration suite.
"""
import pytest

import groups as study_groups


@pytest.fixture()
def group_app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "groups-auth.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    monkeypatch.delenv("GANITRA_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_GROQ_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_OPENROUTER_API_KEY", raising=False)
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    return app


def signup(app, name):
    client = app.test_client()
    slug = name.lower().replace(" ", ".")
    response = client.post("/signup", data={
        "name": name, "username": slug,
        "email": slug + "@example.test",
        "password": "test-password", "confirm": "test-password"})
    assert response.status_code == 302
    with client.session_transaction() as session:
        uid = session["user_id"]
    return client, uid


def make_group(app):
    owner, owner_id = signup(app, "Group Owner")
    member, member_id = signup(app, "Group Member")
    outsider, outsider_id = signup(app, "Outside User")
    owner.post("/groups/phone", data={"phone": "9810000001"})
    member.post("/groups/phone", data={"phone": "9810000002"})
    outsider.post("/groups/phone", data={"phone": "9810000003"})
    group, failures, error = study_groups.create_group(
        owner_id, "Authorization Test", ["9810000002"])
    assert error is None and not failures
    return owner, member, outsider, owner_id, member_id, outsider_id, group["id"]


def test_non_member_cannot_create_poll_or_task(group_app):
    _, _, _, _, _, outsider_id, gid = make_group(group_app)
    assert study_groups.create_poll(gid, outsider_id, "Choose", ["A", "B"]) is False
    assert study_groups.add_task(gid, outsider_id, "Solve exercise 1") is False
    assert study_groups.list_polls(gid) == []
    assert study_groups.list_tasks(gid) == []


def test_member_can_create_poll_and_task(group_app):
    _, member, _, _, member_id, _, gid = make_group(group_app)
    assert study_groups.create_poll(gid, member_id, "Choose", ["A", "B"])
    assert study_groups.add_task(gid, member_id, "Solve exercise 1")
    polls = study_groups.list_polls(gid)
    tasks = study_groups.list_tasks(gid)
    assert len(polls) == 1 and polls[0]["question"] == "Choose"
    assert len(tasks) == 1 and tasks[0]["title"] == "Solve exercise 1"


def test_vote_requires_membership_and_valid_choice(group_app):
    _, member, _, _, member_id, outsider_id, gid = make_group(group_app)
    assert study_groups.create_poll(gid, member_id, "Choose", ["A", "B"])
    poll_id = study_groups.list_polls(gid)[0]["id"]
    assert study_groups.vote_poll(poll_id, outsider_id, 0) is False
    assert study_groups.vote_poll(poll_id, member_id, 4) is False
    assert study_groups.vote_poll(poll_id, member_id, 1) is True
    assert study_groups.list_polls(gid)[0]["votes"] == [0, 1]


def test_pin_requires_admin_and_post_from_same_group(group_app):
    owner, member, _, owner_id, member_id, _, gid = make_group(group_app)
    post, _, error = study_groups.post_message(gid, member_id, "Hello group")
    assert error is None
    assert study_groups.pin_post(gid, member_id, post["id"]) is False
    assert study_groups.pin_post(gid, owner_id, post["id"]) is True
    assert study_groups.pinned_post(gid)["id"] == post["id"]
    assert study_groups.pin_post(gid, owner_id, post["id"] + 9999) is False


def test_closed_group_rejects_poll_task_and_pin(group_app):
    owner, member, _, owner_id, member_id, _, gid = make_group(group_app)
    post, _, error = study_groups.post_message(gid, member_id, "Hello")
    assert error is None
    assert study_groups.close_group(gid, owner_id)[0] is True
    assert study_groups.create_poll(gid, member_id, "Choose", ["A", "B"]) is False
    assert study_groups.add_task(gid, member_id, "Work") is False
    assert study_groups.pin_post(gid, owner_id, post["id"]) is False
    assert study_groups.touch_presence(gid, member_id) == 0
    ok, error = study_groups.add_resource(gid, member_id, "closed.txt", b"no")
    assert not ok and "open group" in error


def test_group_page_loads_shared_keyboard_assets(group_app):
    owner, member, _, _, member_id, _, gid = make_group(group_app)
    page = member.get(f"/groups/{gid}")
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    assert 'data-ganitra-keyboard' in html
    assert 'data-gs-tab="assignments"' in html
    assert 'data-gs-tab="resources"' in html
    assert 'id="gs-chat"' in html
    assert 'id="gs-feed"' in html
    assert 'data-gk-target="#gs-msg"' in html
    # Inline Group scripts live in head_extra, so handlers must wait for the body DOM.
    assert "initGroupTabs,{once:true}" in html
    assert "initGroupLiveUpdates,{once:true}" in html
    assert "ganitra-keyboard.css" in html
    assert "ganitra-keyboard.js" in html
    css = member.get("/static/ganitra-keyboard.css")
    js = member.get("/static/ganitra-keyboard.js")
    assert css.status_code == 200 and b".gk-panel" in css.data
    assert js.status_code == 200 and b"Basic Maths" in js.data
    assert b"Algebra" in js.data and b"Calculus" in js.data
    assert b"Geometry" in js.data and b"Advanced" in js.data
    assert b"ABC English" in js.data
    assert b"renderEnglish" in js.data
    assert b"qwertyuiop" in js.data



def test_group_resources_are_member_scoped_and_bounded(group_app):
    from io import BytesIO
    owner, member, outsider, owner_id, member_id, outsider_id, gid = make_group(group_app)
    ok, error = study_groups.add_resource(gid, member_id, "notes.txt", b"Algebra notes")
    assert ok and error is None
    resources = study_groups.list_resources(gid)
    assert len(resources) == 1 and resources[0]["filename"] == "notes.txt"
    assert study_groups.get_resource(gid, resources[0]["id"], outsider_id) is None
    assert study_groups.get_resource(gid, resources[0]["id"], member_id)["data"] == b"Algebra notes"
    ok, error = study_groups.add_resource(gid, member_id, "payload.exe", b"bad")
    assert not ok and "Unsupported" in error
    ok, error = study_groups.add_resource(gid, member_id, "huge.txt", b"x" * (study_groups.MAX_RESOURCE_BYTES + 1))
    assert not ok and "5 MB" in error


def test_resource_http_upload_download_and_nonmember_denial(group_app):
    from io import BytesIO
    owner, member, outsider, _, _, _, gid = make_group(group_app)
    uploaded = member.post(f"/groups/{gid}/resources", data={
        "file": (BytesIO(b"Group formula notes"), "formula.txt")
    }, content_type="multipart/form-data")
    assert uploaded.status_code == 200
    resource = study_groups.list_resources(gid)[0]
    downloaded = member.get(f"/groups/{gid}/resources/{resource['id']}")
    assert downloaded.status_code == 200
    assert downloaded.data == b"Group formula notes"
    denied = outsider.get(f"/groups/{gid}/resources/{resource['id']}")
    assert denied.status_code == 404


def test_assignment_submission_deadline_and_admin_review(group_app):
    _, member, _, owner_id, member_id, _, gid = make_group(group_app)
    assert study_groups.create_assignment(gid, owner_id, "Algebra worksheet", "Solve Q1-Q5")
    assignment = study_groups.list_assignments(gid, member_id)[0]
    assert assignment["title"] == "Algebra worksheet"
    assert study_groups.submit_assignment(assignment["id"], member_id, "x = 4")
    assert not study_groups.review_submission(assignment["id"], member_id, member_id, "10/10", "Good")
    admin_view = study_groups.list_assignments(gid, owner_id)[0]
    assert admin_view["submissions"][0]["answer"] == "x = 4"
    assert study_groups.review_submission(assignment["id"], owner_id, member_id, "10/10", "Excellent")
    member_view = study_groups.list_assignments(gid, member_id)[0]
    assert member_view["my_submission"]["grade"] == "10/10"
    assert member_view["my_submission"]["feedback"] == "Excellent"


def test_assignment_rejects_nonmember_and_closed_group(group_app):
    _, _, _, owner_id, _, outsider_id, gid = make_group(group_app)
    assert study_groups.create_assignment(gid, owner_id, "Practice")
    assignment = study_groups.list_assignments(gid, owner_id)[0]
    assert not study_groups.submit_assignment(assignment["id"], outsider_id, "unauthorised")
    assert study_groups.close_group(gid, owner_id)[0]
    assert not study_groups.submit_assignment(assignment["id"], owner_id, "late")


def test_resource_http_upload_requires_login_and_open_membership(group_app):
    from io import BytesIO
    owner, member, outsider, owner_id, member_id, outsider_id, gid = make_group(group_app)
    anonymous = group_app.test_client()
    denied_login = anonymous.post(f"/groups/{gid}/resources", data={
        "file": (BytesIO(b"private"), "private.txt")
    }, content_type="multipart/form-data")
    assert denied_login.status_code == 302
    denied_member = outsider.post(f"/groups/{gid}/resources", data={
        "file": (BytesIO(b"private"), "private.txt")
    }, content_type="multipart/form-data")
    assert denied_member.status_code == 404
    assert study_groups.list_resources(gid) == []


def test_live_group_updates_are_member_scoped(group_app):
    owner, member, outsider, _, member_id, _, gid = make_group(group_app)
    post, _, error = study_groups.post_message(gid, member_id, "Live update test")
    assert error is None
    response = member.get(f"/groups/{gid}/updates?after=0")
    assert response.status_code == 200
    payload = response.get_json()
    assert any(item["id"] == post["id"] and item["body"] == "Live update test"
               for item in payload["posts"])
    assert outsider.get(f"/groups/{gid}/updates").status_code == 404
    assert group_app.test_client().get(f"/groups/{gid}/updates").status_code == 401



def test_assignment_http_routes_reject_nonmembers_before_mutation(group_app, monkeypatch):
    _, _, outsider, _, _, _, gid = make_group(group_app)
    calls = []

    def forbidden(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("assignment mutation must not run for a non-member")

    monkeypatch.setattr(study_groups, "create_assignment", forbidden)
    monkeypatch.setattr(study_groups, "submit_assignment", forbidden)
    monkeypatch.setattr(study_groups, "review_submission", forbidden)

    outsider.post(f"/groups/{gid}/assignments", data={"title": "unauthorised"})
    outsider.post(f"/groups/{gid}/assignments/123/submit", data={"answer": "x=2"})
    outsider.post(f"/groups/{gid}/assignments/123/review", data={
        "student_id": "2", "grade": "10/10"
    })
    assert calls == []
