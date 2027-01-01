"""Phase 1 regression: cross-group isolation (privacy).

Drafted by Groq (development workforce), corrected by Muse to
module-level calls and the established fixture/signup pattern.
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


def _signup(app, name):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    resp = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test", "class": "8", "board": "CBSE",
        "password": "group-page-auth-test", "confirm": "group-page-auth-test",
    }, follow_redirects=False)
    assert resp.status_code == 302
    return client


def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]


def _group(app, owner_name, owner_phone, member_name, member_phone, gname):
    owner = _signup(app, owner_name)
    owner.post("/groups/phone", data={"phone": owner_phone})
    member = _signup(app, member_name)
    member.post("/groups/phone", data={"phone": member_phone})
    owner.post("/groups/create", data={
        "name": gname, "member_phones": member_phone})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return group_id, owner, member


@pytest.fixture
def two_groups(app):
    gid_a, owner_a, member_a = _group(
        app, "Iso Owner A", "9871111111", "Iso Member A", "9872222222",
        "Isolation A")
    gid_b, owner_b, member_b = _group(
        app, "Iso Owner B", "9873333333", "Iso Member B", "9874444444",
        "Isolation B")
    post_b, _, err = study_groups.post_message(
        gid_b, _uid(member_b), "hello from group B doston")
    assert err is None and post_b
    return gid_a, owner_a, member_a, gid_b, owner_b, member_b, post_b


def test_cross_group_react_report_pin_blocked(two_groups):
    gid_a, owner_a, member_a, gid_b, owner_b, member_b, post_b = two_groups
    ok, err = study_groups.toggle_reaction(
        gid_b, _uid(member_a), post_b["id"], "👍")
    assert ok is False and err
    ok, err = study_groups.report_post(gid_b, _uid(member_a), post_b["id"])
    assert ok is False and err
    assert study_groups.pin_post(gid_b, _uid(owner_a), post_b["id"]) is False
    assert study_groups.pinned_post(gid_b, _uid(owner_b)) is None


def test_cross_group_poll_task_blocked_and_hidden(two_groups):
    gid_a, owner_a, member_a, gid_b, owner_b, member_b, post_b = two_groups
    assert study_groups.create_poll(
        gid_b, _uid(owner_b), "Kal test hai?", ["Haan", "Nahi"])
    assert study_groups.add_task(gid_b, _uid(owner_b), "Chapter 5 revise")
    poll_id = study_groups.list_polls(gid_b, _uid(owner_b))[0]["id"]
    task_id = study_groups.list_tasks(gid_b, _uid(owner_b))[0]["id"]
    assert study_groups.vote_poll(
        gid_b, poll_id, _uid(member_a), 0) is False
    assert study_groups.done_task(
        gid_b, task_id, _uid(member_a)) is False
    assert study_groups.list_polls(gid_b, _uid(member_a)) == []
    assert study_groups.list_tasks(gid_b, _uid(member_a)) == []
    assert study_groups.pin_post(gid_b, _uid(owner_b), post_b["id"]) is True
    assert study_groups.pinned_post(gid_b, _uid(member_a)) is None
    assert study_groups.pinned_post(gid_b, _uid(member_b))["id"] == post_b["id"]


def test_cross_group_reply_reference_dropped(two_groups):
    gid_a, owner_a, member_a, gid_b, owner_b, member_b, post_b = two_groups
    post_a, _, err = study_groups.post_message(
        gid_a, _uid(member_a), "yeh hamara group A hai",
        reply_to=post_b["id"])
    assert err is None and post_a
    assert post_a["reply_to"] is None
    bodies_a = [p["body"] for p in study_groups.list_posts(gid_a)]
    assert "hello from group B doston" not in bodies_a
