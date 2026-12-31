"""Phase 4 regressions: group route authorization and API-free answers."""
import re
import pytest
import groups as study_groups

@pytest.fixture()
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "phase4.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app

def _signup(app, name):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    response = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test", "class": "10",
        "board": "CBSE", "password": "phase4-route-password",
        "confirm": "phase4-route-password",
    })
    assert response.status_code == 302
    return client

def _uid(client):
    with client.session_transaction() as session:
        return session["user_id"]

@pytest.fixture()
def group_clients(app):
    admin = _signup(app, "Phase Four Admin")
    member = _signup(app, "Phase Four Member")
    outsider = _signup(app, "Phase Four Outsider")
    admin.post("/groups/phone", data={"phone": "9860000001"})
    member.post("/groups/phone", data={"phone": "9860000002"})
    outsider.post("/groups/phone", data={"phone": "9860000003"})
    response = admin.post("/groups/create", data={
        "name": "Phase Four Private Group", "member_phones": "9860000002",
    })
    assert response.status_code in (200, 302)
    group_id = study_groups.list_groups_for(_uid(admin))[0]["id"]
    post, _generated, error = study_groups.post_message(group_id, _uid(admin), "PHASE4_PRIVATE_MARKER")
    assert error is None
    study_groups.create_poll(group_id, _uid(admin), "Pick one", ["A", "B"])
    study_groups.add_task(group_id, _uid(admin), "Private task")
    return group_id, admin, member, outsider, post["id"]

def test_nonmember_cannot_reach_any_group_mutation_handler(group_clients, monkeypatch):
    group_id, _admin, _member, outsider, post_id = group_clients
    def forbidden(*_args, **_kwargs):
        pytest.fail("non-member reached a group mutation helper")
    for name in ("pin_post", "create_poll", "vote_poll", "add_task", "done_task", "post_message", "toggle_reaction", "add_member", "remove_member", "leave_group", "close_group", "report_post"):
        monkeypatch.setattr(study_groups, name, forbidden)
    actions = [
        (f"/groups/{group_id}/pin", {"post_id": str(post_id)}),
        (f"/groups/{group_id}/poll", {"question": "x", "opt1": "a", "opt2": "b"}),
        (f"/groups/{group_id}/vote", {"poll_id": "1", "choice": "0"}),
        (f"/groups/{group_id}/task", {"title": "intrusion"}),
        (f"/groups/{group_id}/task_done", {"task_id": "1"}),
        (f"/groups/{group_id}/post", {"text": "intrusion"}),
        (f"/groups/{group_id}/react", {"post_id": str(post_id), "emoji": "👍"}),
        (f"/groups/{group_id}/add", {"phone": "9860000004"}),
        (f"/groups/{group_id}/remove", {"user_id": "2"}),
        (f"/groups/{group_id}/leave", {}),
        (f"/groups/{group_id}/close", {}),
        (f"/groups/{group_id}/report", {"post_id": str(post_id), "reason": "x"}),
    ]
    for path, data in actions:
        response = outsider.post(path, data=data)
        assert response.status_code == 200
        body = response.get_data(as_text=True)
        assert "Phase Four Private Group" not in body
        assert "PHASE4_PRIVATE_MARKER" not in body

def test_nonmember_cannot_read_group_posts_members_pins_polls_or_tasks(group_clients, monkeypatch):
    group_id, _admin, _member, outsider, _post_id = group_clients
    def forbidden(*_args, **_kwargs):
        pytest.fail("non-member reached a private group read helper")
    for name in ("list_members", "list_posts", "invite_code_for", "touch_presence", "pinned_post", "list_polls", "list_tasks"):
        monkeypatch.setattr(study_groups, name, forbidden)
    response = outsider.get(f"/groups/{group_id}")
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "Phase Four Private Group" not in body
    assert "PHASE4_PRIVATE_MARKER" not in body

def test_non_admin_member_cannot_pin_add_remove_or_close(group_clients):
    group_id, admin, member, _outsider, post_id = group_clients
    uid = _uid(member)
    assert study_groups.is_member(group_id, uid)
    assert study_groups.pin_post(group_id, uid, post_id) is False
    assert study_groups.add_member(group_id, uid, "9860000003")[0] is False
    assert study_groups.remove_member(group_id, uid, _uid(admin))[0] is False
    assert study_groups.close_group(group_id, uid)[0] is False
    assert study_groups.get_group(group_id)["closed_at"] is None

def test_group_name_call_is_local_only_and_declines_unknown_questions(monkeypatch):
    import fallback
    def forbidden(*_args, **_kwargs):
        pytest.fail("group name-call entered the retired provider fallback")
    monkeypatch.setattr(fallback, "_verified_ai_answer", forbidden)
    answer = study_groups._named_answer("Ganitra, what is the capital of India?")
    assert answer is not None
    assert "New Delhi" in answer["answer"]
    assert study_groups._named_answer("Ganitra, who won a local school contest yesterday?") is None

def test_groups_module_has_no_obsolete_provider_references():
    from pathlib import Path
    source = (Path(__file__).resolve().parent.parent / "groups.py").read_text(encoding="utf-8")
    assert re.search(r"\\b(?:Gemini|Groq|OpenRouter)\\b", source, re.I) is None
