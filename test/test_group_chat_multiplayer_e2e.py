"""Authenticated multi-user group chat regression tests.

These exercise the Flask routes with separate signed-in browser sessions,
not direct calls pretending to be HTTP clients.
"""
import pytest

import groups as study_groups


@pytest.fixture()
def multiplayer(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "multiplayer.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app

    app = create_app()
    app.config["TESTING"] = True

    def signup(name, phone):
        client = app.test_client()
        username = name.lower().replace(" ", ".")
        response = client.post("/signup", data={
            "name": name, "username": username,
            "email": username + "@example.test", "class": "8",
            "board": "CBSE", "goal": "Doctor", "hobby": "Cricket",
            "favourite": "Pizza", "password": "test-group-pass",
            "confirm": "test-group-pass",
        })
        assert response.status_code == 302
        assert client.post("/groups/phone", data={"phone": phone}).status_code == 200
        with client.session_transaction() as session:
            uid = session["user_id"]
        return client, uid

    admin, admin_id = signup("Room Admin", "9800000101")
    member, member_id = signup("Room Member", "9800000102")
    outsider, outsider_id = signup("Room Outsider", "9800000103")
    group, failures, error = study_groups.create_group(
        admin_id, "Concurrent Maths Room", ["9800000102"])
    assert group and not error and not failures
    monkeypatch.setattr(study_groups, "_solve", lambda _text: {
        "answer": "", "steps": [], "fallback_kind": "nonmaths",
        "plain": True,
    })
    return {
        "app": app, "admin": admin, "member": member,
        "outsider": outsider, "admin_id": admin_id,
        "member_id": member_id, "outsider_id": outsider_id,
        "group_id": group["id"],
    }


def test_duplicate_form_retry_with_same_client_key_is_idempotent(multiplayer):
    w = multiplayer
    gid = w["group_id"]
    payload = {
        "text": "same message, retried after a slow response",
        "client_message_id": "retry-key-001",
    }
    first = w["member"].post(f"/groups/{gid}/post", data=payload)
    second = w["member"].post(f"/groups/{gid}/post", data=payload)
    assert first.status_code == second.status_code == 200
    matches = [p for p in study_groups.list_posts(gid)
               if p["body"] == payload["text"]]
    assert len(matches) == 1


def test_authenticated_members_exchange_and_reload_messages(multiplayer):
    w = multiplayer
    gid = w["group_id"]
    a = w["member"].post(f"/groups/{gid}/post", data={
        "text": "Namaste dosto 👋 2 + 2 = 4"})
    b = w["admin"].post(f"/groups/{gid}/post", data={
        "text": "Wa alaikum salaam — sahi jawab!"})
    assert a.status_code == b.status_code == 200
    refreshed = w["member"].get(f"/groups/{gid}")
    body = refreshed.get_data(as_text=True)
    assert "Namaste dosto" in body
    assert "Wa alaikum salaam" in body
    posts = study_groups.list_posts(gid)
    assert [p["body"] for p in posts if p["author_id"] in
            (w["admin_id"], w["member_id"])][-2:] == [
                "Namaste dosto 👋 2 + 2 = 4",
                "Wa alaikum salaam — sahi jawab!",
            ]


def test_nonmember_cannot_read_or_write_private_group(multiplayer):
    w = multiplayer
    gid = w["group_id"]
    secret = "private-marker-mp-8842"
    post, _answers, error = study_groups.post_message(
        gid, w["member_id"], secret)
    assert post and error is None
    page = w["outsider"].get(f"/groups/{gid}")
    assert secret not in page.get_data(as_text=True)
    response = w["outsider"].post(f"/groups/{gid}/post", data={
        "text": "outsider-injection"})
    assert "Concurrent Maths Room" not in response.get_data(as_text=True)
    assert not any(p["body"] == "outsider-injection"
                   for p in study_groups.list_posts(gid))
