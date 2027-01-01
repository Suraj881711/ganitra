"""Phase 1 regression: Ganitra kab bole, kab chup rahe.

Explicit trigger forms from Suraj's 31 Dec 2026 Phase 1 order:
@mention, "Ganitra se pucho", clear maths without name, and
silence in normal chat. Drafted by Groq (development workforce),
checked/corrected by Muse against groups.py post_message at
main aa86d5e (phone setup route, post body key).
"""
import pytest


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
        "email": f"{username}@example.test", "class": "8",
        "board": "CBSE", "password": "group-page-auth-test",
        "confirm": "group-page-auth-test"}, follow_redirects=False)
    assert resp.status_code == 302
    return client


def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]


import groups as study_groups


@pytest.fixture
def group_and_clients(app):
    owner = _signup(app, "Group Owner")
    owner.post("/groups/phone", data={"phone": "9800000000"})
    member = _signup(app, "Group Member")
    member.post("/groups/phone", data={"phone": "9811111111"})
    owner.post("/groups/create", data={
        "name": "Private Maths Group", "member_phones": "9811111111"})
    groups = study_groups.list_groups_for(_uid(owner))
    assert groups
    return groups[0]["id"], owner, member


def test_at_mention_maths_is_answered(group_and_clients):
    group_id, owner, _member = group_and_clients
    _post, ganitra, error = study_groups.post_message(
        group_id, _uid(owner), "@Ganitra 12 + 8 kitna hota hai?")
    assert error is None
    assert len(ganitra) == 1
    assert "20" in ganitra[0]["body"]


def test_ganitra_se_pucho_maths_is_answered(group_and_clients):
    group_id, owner, _member = group_and_clients
    _post, ganitra, error = study_groups.post_message(
        group_id, _uid(owner), "Ganitra se pucho, 15 + 5 kitna hai?")
    assert error is None
    assert len(ganitra) == 1
    assert "20" in ganitra[0]["body"]


def test_clear_maths_without_name_is_answered(group_and_clients):
    group_id, owner, _member = group_and_clients
    _post, ganitra, error = study_groups.post_message(
        group_id, _uid(owner), "12 + 8")
    assert error is None
    assert len(ganitra) == 1
    assert "Answer: 20" in ganitra[0]["body"]


def test_normal_chat_stays_silent(group_and_clients):
    group_id, owner, _member = group_and_clients
    _post, ganitra, error = study_groups.post_message(
        group_id, _uid(owner), "kal school band hai kya, koi batao")
    assert error is None
    assert ganitra == []
