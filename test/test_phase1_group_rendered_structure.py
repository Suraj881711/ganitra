"""Phase 1 regression: rendered group page has one composer/invite/typing.

After PR #25 un-commented template lines 39-241 (cream/teal style, header,
invite box), guard against duplicate/conflicting UI in rendered HTML:
exactly one composer, invite box, typing line; no duplicate id attributes.
Drafted by Groq (development workforce), checked/corrected by Muse.
"""
import collections
import re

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


@pytest.fixture
def group_and_clients(app):
    owner = _signup(app, "Group Owner")
    owner.post("/groups/phone", data={"phone": "9800000000"})
    member = _signup(app, "Group Member")
    member.post("/groups/phone", data={"phone": "9811111111"})
    owner.post("/groups/create", data={
        "name": "Private Maths Group", "member_phones": "9811111111"})
    group_id = study_groups.list_groups_for(_uid(owner))[0]["id"]
    return group_id, owner, member


def test_group_rendered_structure_no_duplicate_ui(group_and_clients):
    group_id, owner, _member = group_and_clients
    resp = owner.get(f"/groups/{group_id}")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert html.count('class="acct-list gs-composer"') == 1
    assert html.count('id="gs-msg"') == 1
    assert html.count('class="gs-invitebox"') == 1
    assert html.count('id="gs-invite-url"') == 1
    assert html.count('id="gs-typing"') == 1
    assert "Private Maths Group" in html
    assert "#f7f4ec" in html  # cream (wave234)
    assert "#087f78" in html  # teal
    ids = re.findall(r'id="([^"]+)"', html)
    duplicates = [i for i, n in collections.Counter(ids).items() if n > 1]
    assert not duplicates, f"Duplicate id attributes: {duplicates}"
