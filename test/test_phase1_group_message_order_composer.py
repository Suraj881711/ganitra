"""Phase 1 regression: group message persist/order, composer, members.

Drafted by Groq (development workforce), checked/corrected by Muse
against groups.py and templates/group.html at main 2e58369.
"""
import pytest

@pytest.fixture
def app(tmp_path, monkeypatch):
    # Set environment variables for a clean test environment
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "ganitra.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    for key in ("GANITRA_GEMINI_API_KEY", "GANITRA_GROQ_API_KEY", "GANITRA_OPENROUTER_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    # Import and create the Flask app with testing config
    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app

def _signup(app, name, class_num="8"):
    client = app.test_client()
    username = name.lower().replace(" ", ".")
    email = f"{username}@example.test"
    data = {
        "name": name,
        "username": username,
        "email": email,
        "class": class_num,
        "board": "CBSE",
        "password": "group-page-auth-test",
        "confirm": "group-page-auth-test",
    }
    resp = client.post("/signup", data=data, follow_redirects=False)
    assert resp.status_code == 302
    return client

def _uid(client):
    with client.session_transaction() as sess:
        return sess["user_id"]

import groups as study_groups

@pytest.fixture
def group_and_clients(app):
    # Owner signup and setup
    owner = _signup(app, "Group Owner")
    owner.post("/groups/phone", data={"phone": "9800000000"})
    # Member signup and setup
    member = _signup(app, "Group Member")
    member.post("/groups/phone", data={"phone": "9811111111"})
    # Owner creates a private group with the member's phone
    owner.post(
        "/groups/create",
        data={"name": "Private Maths Group", "member_phones": "9811111111"},
    )
    # Retrieve the created group id
    owner_id = _uid(owner)
    groups = study_groups.list_groups_for(owner_id)
    assert groups, "No groups found after creation"
    group_id = groups[0]["id"]
    return group_id, owner, member

def test_group_messages_persist_in_order(group_and_clients):
    group_id, owner, member = group_and_clients
    owner_id = _uid(owner)
    member_id = _uid(member)

    markers = [
        "MSG_ORDER_ONE",
        "MSG_ORDER_TWO",
        "MSG_ORDER_THREE",
        "MSG_ORDER_FOUR",
        "MSG_ORDER_FIVE",
        "MSG_ORDER_SIX",
    ]

    # Alternate posting: owner, member, owner, member, ...
    for i, marker in enumerate(markers):
        author_id = owner_id if i % 2 == 0 else member_id
        post_dict, generated, error = study_groups.post_message(
            group_id, author_id, marker
        )
        assert error is None
        assert generated == []

    posts = study_groups.list_posts(group_id)
    bodies = [p["body"] for p in posts if p["body"] in markers]

    assert bodies == markers, "Posts are not in the expected order"

    ids = [p["id"] for p in posts if p["body"] in markers]
    assert ids == sorted(ids), "Post IDs are not strictly increasing"

def test_group_messages_survive_reload_via_page(group_and_clients):
    group_id, owner, member = group_and_clients
    owner_id = _uid(owner)

    marker1 = "PAGE_RELOAD_MARKER_ONE"
    marker2 = "PAGE_RELOAD_MARKER_TWO"

    # Post via HTTP route as owner
    owner.post(f"/groups/{group_id}/post", data={"text": marker1})
    # Post via HTTP route as member
    member.post(f"/groups/{group_id}/post", data={"text": marker2})

    # Reload group page as member
    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)

    assert marker1 in html
    assert marker2 in html
    assert html.index(marker1) < html.index(marker2), "Marker order incorrect in page HTML"

def test_group_composer_reachable_in_page(group_and_clients):
    group_id, _, member = group_and_clients
    resp = member.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)

    assert "gs-composer" in html
    assert f'action="/groups/{group_id}/post"' in html
    assert 'id="gs-msg"' in html
    assert 'name="text"' in html

def test_member_count_and_list_after_create(group_and_clients):
    group_id, owner, member = group_and_clients
    owner_id = _uid(owner)
    member_id = _uid(member)

    members = study_groups.list_members(group_id)
    member_ids = {m["id"] for m in members}
    assert member_ids == {owner_id, member_id}, "Group members mismatch"

    groups = study_groups.list_groups_for(owner_id)
    target_group = next((g for g in groups if g["id"] == group_id), None)
    assert target_group is not None, "Created group not found in list_groups_for"
    if "member_count" in target_group:
        assert target_group["member_count"] == 2, "Member count should be 2"
