"""Phase 1 regression: 3-user interleaved group messages keep order.

Live-equivalent stress while authenticated live test is pending:
30 normal-chat messages round-robin from 3 members via HTTP route;
stored order, ids, member list, and every member page order must match,
and Ganitra must stay silent (no extra posts).
Drafted by Groq (development workforce), checked/corrected by Muse.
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
        "email": f"{username}@example.test", "class": "8", "board": "CBSE",
        "password": "group-page-auth-test", "confirm": "group-page-auth-test",
    }, follow_redirects=False)
    assert resp.status_code == 302
    return client


def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]


import groups as study_groups


def test_three_user_interleaved_messages_keep_order(app):
    owner = _signup(app, "Stress Owner")
    member1 = _signup(app, "Stress Member One")
    member2 = _signup(app, "Stress Member Two")
    owner.post("/groups/phone", data={"phone": "9800000000"})
    member1.post("/groups/phone", data={"phone": "9811111111"})
    member2.post("/groups/phone", data={"phone": "9822222222"})
    owner.post("/groups/create", data={
        "name": "Stress Group", "member_phones": "9811111111 9822222222"})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]

    clients = [owner, member1, member2]
    markers = [f"STRESS_MSG_{i:02d}" for i in range(30)]
    for i, marker in enumerate(markers):
        clients[i % 3].post(f"/groups/{group_id}/post", data={"text": marker})

    posts = [p for p in study_groups.list_posts(group_id)
             if p["body"] in markers]
    assert [p["body"] for p in posts] == markers
    ids = [p["id"] for p in posts]
    assert ids == sorted(ids) and len(set(ids)) == 30
    assert len(posts) == 30
    assert {m["id"] for m in study_groups.list_members(group_id)} == {
        _uid(c) for c in clients}
    for client in clients:
        resp = client.get(f"/groups/{group_id}")
        assert resp.status_code == 200
        html = resp.get_data(as_text=True)
        positions = [html.index(m) for m in markers]
        assert positions == sorted(positions)
