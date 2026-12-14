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

    # Keep the platform owner distinct from the group creator/admin.
    owner, owner_id = signup("Platform Owner", "9800000100")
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
        "app": app, "owner": owner, "owner_id": owner_id,
        "admin": admin, "member": member, "outsider": outsider,
        "admin_id": admin_id, "member_id": member_id,
        "outsider_id": outsider_id,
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



def test_invite_join_and_admin_only_membership_changes(multiplayer):
    w = multiplayer
    gid = w["group_id"]
    code = study_groups.invite_code_for(gid)
    joined = w["outsider"].get(f"/groups/join/{code}")
    assert joined.status_code == 302
    assert study_groups.is_member(gid, w["outsider_id"])

    # A regular member cannot add anyone; only the current admin can.
    extra_client = w["app"].test_client()
    extra_client.environ_base["REMOTE_ADDR"] = "198.51.100.44"
    username = "new.student"
    response = extra_client.post("/signup", data={
        "name": "New Student", "username": username,
        "email": username + "@example.test", "class": "8",
        "board": "CBSE", "goal": "Doctor", "hobby": "Cricket",
        "favourite": "Pizza", "password": "test-group-pass",
        "confirm": "test-group-pass",
    })
    assert response.status_code == 302
    extra_client.post("/groups/phone", data={"phone": "9800000104"})
    with extra_client.session_transaction() as session:
        new_id = session["user_id"]
    assert w["member"].post(f"/groups/{gid}/add",
                            data={"phone": "9800000104"}).status_code == 200
    assert not study_groups.is_member(gid, new_id)
    assert w["admin"].post(f"/groups/{gid}/add",
                           data={"phone": "9800000104"}).status_code == 200
    assert study_groups.is_member(gid, new_id)
    assert w["member"].post(f"/groups/{gid}/remove",
                            data={"user_id": str(new_id)}).status_code == 200
    assert study_groups.is_member(gid, new_id)
    assert w["admin"].post(f"/groups/{gid}/remove",
                           data={"user_id": str(new_id)}).status_code == 200
    assert not study_groups.is_member(gid, new_id)


def test_concurrent_authenticated_posts_are_persisted_in_order(multiplayer):
    from concurrent.futures import ThreadPoolExecutor

    w = multiplayer
    gid = w["group_id"]
    jobs = [
        (w["member"], "Asha: simultaneous message 👋"),
        (w["admin"], "Admin: 2 + 2 = 4"),
    ]
    def send(job):
        client, text = job
        response = client.post(f"/groups/{gid}/post", data={
            "text": text, "client_message_id": "parallel-" + str(len(text))
        })
        return response.status_code
    with ThreadPoolExecutor(max_workers=2) as pool:
        statuses = list(pool.map(send, jobs))
    assert statuses == [200, 200]
    posts = [p for p in study_groups.list_posts(gid)
             if p["body"] in {x[1] for x in jobs}]
    assert len(posts) == 2
    assert posts[0]["created_at"] <= posts[1]["created_at"]


def test_whitespace_length_xss_and_reactions(multiplayer):
    w = multiplayer
    gid = w["group_id"]
    empty = w["member"].post(f"/groups/{gid}/post", data={"text": "   "})
    assert empty.status_code == 200
    assert not any(p["body"] == "" for p in study_groups.list_posts(gid))

    hostile = '<script>alert("xss")</script> नमस्ते 🙂'
    response = w["member"].post(f"/groups/{gid}/post", data={
        "text": hostile, "client_message_id": "xss-key"
    })
    body = response.get_data(as_text=True)
    assert hostile not in body
    assert "&lt;script&gt;" in body
    post = next(p for p in study_groups.list_posts(gid)
                if p["body"] == hostile)
    assert study_groups.toggle_reaction(gid, w["member_id"],
                                        post["id"], "👍") == (True, None)
    assert study_groups.toggle_reaction(gid, w["member_id"],
                                        post["id"], "👍") == (True, None)
    assert not any(r["emoji"] == "👍" for r in
                   study_groups.list_posts(gid)[-1]["reactions"])

    long_text = "हिंग्लिश-" * 180
    w["admin"].post(f"/groups/{gid}/post", data={
        "text": long_text, "client_message_id": "long-key"
    })
    saved = next(p for p in study_groups.list_posts(gid)
                 if p["body"].startswith("हिंग्लिश-"))
    assert len(saved["body"]) <= study_groups.MAX_POST_CHARS


def test_admin_leave_transfers_admin_to_remaining_member(multiplayer):
    w = multiplayer
    gid = w["group_id"]
    response = w["admin"].post(f"/groups/{gid}/leave")
    assert response.status_code == 302
    group = study_groups.get_group(gid)
    assert group["admin_id"] == w["member_id"]
    assert group["closed_at"] is None
    assert study_groups.is_member(gid, w["member_id"])


def test_group_creation_form_and_separate_platform_owner_permissions(multiplayer):
    w = multiplayer
    assert w["owner_id"] == study_groups.OWNER_ID
    assert w["admin_id"] != study_groups.OWNER_ID

    # Exercise the actual create form route, not only the storage helper.
    created = w["admin"].post("/groups/create", data={
        "name": "Created through the group form",
        "member_phones": "9800000103",
    })
    assert created.status_code == 302
    created_groups = study_groups.list_groups_for(w["admin_id"])
    created_group = next(
        g for g in created_groups
        if g["name"] == "Created through the group form")
    assert study_groups.is_member(created_group["id"], w["outsider_id"])

    # Owner dashboard is a distinct platform-level role. It must not
    # accidentally grant the owner ordinary member-page access or
    # group-admin actions through the member route.
    assert w["owner"].get("/owner/groups").status_code == 200
    private_page = w["owner"].get(f"/groups/{w['group_id']}")
    assert "Concurrent Maths Room" not in private_page.get_data(as_text=True)
    w["owner"].post(f"/groups/{w['group_id']}/remove", data={
        "user_id": str(w["member_id"])
    })
    assert study_groups.is_member(w["group_id"], w["member_id"])

    # The owner-only dashboard endpoint can perform the platform override.
    w["owner"].post(f"/owner/groups/{w['group_id']}/remove", data={
        "user_id": str(w["member_id"])
    })
    assert not study_groups.is_member(w["group_id"], w["member_id"])
    assert w["admin"].get("/owner/groups").status_code == 302


def test_group_name_xss_is_escaped_and_member_can_leave(multiplayer):
    w = multiplayer
    hostile_name = '<script>alert("group-xss")</script> Algebra'
    created = w["admin"].post("/groups/create", data={
        "name": hostile_name,
        "member_phones": "9800000103",
    })
    assert created.status_code == 302
    group_id = int(created.headers["Location"].rstrip("/").split("/")[-1])
    page = w["admin"].get(f"/groups/{group_id}")
    html = page.get_data(as_text=True)
    assert hostile_name not in html
    assert "&lt;script&gt;" in html
    assert study_groups.get_group(group_id)["name"] == hostile_name

    # A regular member may leave without changing the current admin.
    left = w["member"].post(f"/groups/{w['group_id']}/leave")
    assert left.status_code == 302
    assert not study_groups.is_member(w["group_id"], w["member_id"])
    assert study_groups.get_group(w["group_id"])["admin_id"] == w["admin_id"]
