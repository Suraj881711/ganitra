"""Phase 1: closed group read-only consistency, part 2.

Closed group already refuses post/invite/poll/task. Reaction toggle
(member activity) and typing ping must also be refused. Safety report
stays allowed even when closed; admin pin is housekeeping and stays.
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
    owner = _signup(app, "Closed Two Owner", "9866666666")
    member = _signup(app, "Closed Two Member", "9877777777")
    owner.post("/groups/create", data={
        "name": "Closed Reaction", "member_phones": "9877777777"})
    gid = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return gid, owner, member


def test_closed_group_refuses_reaction_and_typing(app, group):
    gid, owner, member = group
    ouid, muid = _uid(owner), _uid(member)
    post, _ganitra, err = study_groups.post_message(gid, ouid, "Kal test hai")
    assert err is None and post
    pid = post["id"]
    ok, err = study_groups.toggle_reaction(gid, muid, pid, "👍")
    assert ok is True and err is None
    assert study_groups.touch_typing(gid, muid) is True
    ok, err = study_groups.close_group(gid, ouid)
    assert ok is True and err is None
    ok, err = study_groups.toggle_reaction(gid, muid, pid, "❤️")
    assert ok is False and err
    assert study_groups.touch_typing(gid, muid) is False


def test_closed_group_report_and_admin_pin_still_work(app, group):
    gid, owner, member = group
    ouid, muid = _uid(owner), _uid(member)
    post, _ganitra, err = study_groups.post_message(gid, ouid, "Notice padho")
    assert err is None and post
    pid = post["id"]
    ok, err = study_groups.close_group(gid, ouid)
    assert ok is True and err is None
    ok, err = study_groups.report_post(gid, muid, pid, "check karo")
    assert ok is True and err is None
    assert study_groups.pin_post(gid, ouid, pid) is True
    pinned = study_groups.pinned_post(gid, muid)
    assert pinned and pinned["id"] == pid
