"""Wave 384: stale CSRF token must heal itself, not tell the
student to reload.

Live screenshot (12 Dec 2026): "diff ki formula chahiye" and
"give me diff formula list" both answered "This request could
not be verified. Please reload the page and try again." The
page held a stale token (service-worker-cached shell / token
rotated by a login elsewhere), and reloading served the same
stale shell — a loop with no way out.

Fix pinned here:
1. The API 403 body carries the session's CURRENT token, so
   base.html's fetch wrapper can adopt it and retry the same
   request once, invisibly — the formula arrives.
2. A session with NO token yet also gets one minted in the
   403 body, and the retry with it succeeds.
3. The wrapper in base.html actually implements the
   adopt-and-retry (and installs even with an empty meta).
4. Form posts are unchanged: still a clean 403 page, no token
   leaked into HTML.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest  # noqa: E402

from app import create_app  # noqa: E402

ORIGIN = {"Origin": "http://localhost"}
BASE = os.path.join(os.path.dirname(__file__), "..",
                    "templates", "base.html")


@pytest.fixture(autouse=True)
def _isolated_db(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))


def _client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def _meta_token(client):
    resp = client.get("/")
    assert resp.status_code == 200
    match = re.search(r'name="csrf-token" content="([^"]+)"',
                      resp.get_data(as_text=True))
    assert match
    return match.group(1)


def _ask_diff_formula(client, token):
    return client.post(
        "/api/solve",
        json={"question": "diff ki formula chahiye"},
        headers=dict(ORIGIN, **{"X-CSRFToken": token}))


def test_stale_token_403_carries_fresh_token_and_retry_works():
    client = _client()
    real = _meta_token(client)
    # The screenshot: the page sends a token the session no
    # longer holds.
    resp = _ask_diff_formula(client, "stale-token-from-cache")
    assert resp.status_code == 403
    data = resp.get_json()
    assert data["error"] == "csrf_failed"
    assert data["csrf_token"] == real
    # The wrapper's invisible retry: same request, fresh token.
    retry = _ask_diff_formula(client, data["csrf_token"])
    assert retry.status_code == 200
    body = retry.get_data(as_text=True)
    assert "could not be verified" not in body
    assert "formula" in body.lower()


def test_no_token_yet_403_mints_one_and_retry_works():
    client = _client()
    # No page load first: the session holds no token at all
    # (a cached shell whose cookie expired).
    resp = _ask_diff_formula(client, "")
    assert resp.status_code == 403
    fresh = resp.get_json()["csrf_token"]
    assert fresh and len(fresh) >= 32
    retry = _ask_diff_formula(client, fresh)
    assert retry.status_code == 200
    assert "formula" in retry.get_data(as_text=True).lower()


def test_form_post_403_unchanged_no_token_in_html():
    client = _client()
    real = _meta_token(client)
    resp = client.post(
        "/login",
        data={"name": "Nobody", "password": "topsecret1",
              "csrf_token": "stale-token-from-cache"},
        headers=ORIGIN)
    assert resp.status_code == 403
    assert "could not be verified" in resp.get_data(as_text=True)
    assert real not in resp.get_data(as_text=True)


def test_base_wrapper_adopts_and_retries_once():
    html = open(BASE, encoding="utf-8").read()
    # Installs even when the meta token is empty (the old
    # early return left such a shell with no healing at all).
    assert "if (!token) return;" not in html
    assert "adoptToken" in html
    assert 'data.error !== "csrf_failed"' in html
    assert "data.csrf_token" in html
    # Exactly one retry: the retried flag stops a second 403
    # from looping.
    assert "retried" in html
    assert "resp.status !== 403" in html
    # Adopting also refreshes hidden form fields, so a later
    # classic form post uses the fresh token too.
    assert 'input[name="csrf_token"]' in html
