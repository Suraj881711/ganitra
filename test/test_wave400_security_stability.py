"""Wave 400: session revocation, shared request budgets and DB recovery."""
import sqlite3

import pytest

import accounts
from app import create_app
from rate_limit import allow_request


@pytest.fixture()
def isolated_db(tmp_path, monkeypatch):
    path = str(tmp_path / "ganitra-security.sqlite3")
    monkeypatch.setenv("GANITRA_DB_PATH", path)
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    return path


def test_rate_limit_is_shared_between_independent_app_workers(isolated_db):
    # Two independent calls/connections see the same persisted rolling budget.
    assert allow_request("solve-test", "student:42", 2, 60) is True
    assert allow_request("solve-test", "student:42", 2, 60) is True
    assert allow_request("solve-test", "student:42", 2, 60) is False
    # A different student has an independent budget.
    assert allow_request("solve-test", "student:43", 2, 60) is True


def test_rate_limit_stores_no_raw_identity(isolated_db):
    allow_request("solve-test", "ip:192.0.2.99", 3, 60)
    conn = sqlite3.connect(isolated_db)
    try:
        row = conn.execute(
            "SELECT client_hash FROM request_rate_limits").fetchone()
    finally:
        conn.close()
    assert row and "192.0.2.99" not in row[0]
    assert len(row[0]) == 64


def test_deleted_account_session_is_revoked(isolated_db, monkeypatch):
    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()
    with client.session_transaction() as sess:
        sess["user_id"] = 987654321
        sess["user_name"] = "stale"
    monkeypatch.setattr(accounts, "get_user_by_id", lambda _uid: None)
    response = client.get("/api/chats")
    assert response.status_code == 401
    with client.session_transaction() as sess:
        assert "user_id" not in sess


def test_database_outage_returns_retryable_json_not_html(
        isolated_db, monkeypatch):
    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()
    with client.session_transaction() as sess:
        sess["user_id"] = 17
    def unavailable(_uid):
        raise sqlite3.OperationalError("database is locked")
    monkeypatch.setattr(accounts, "get_user_by_id", unavailable)
    response = client.get("/api/chats")
    assert response.status_code == 503
    assert response.is_json
    assert response.get_json()["error"] == "service_unavailable"
    assert response.headers["Retry-After"] == "2"


def test_database_connections_configure_busy_timeout(isolated_db):
    accounts.init_db()
    conn = accounts._connect()
    try:
        assert conn.execute("PRAGMA busy_timeout").fetchone()[0] == 5000
    finally:
        conn.close()


def test_chat_threads_cannot_be_read_or_mutated_by_another_student(
        isolated_db):
    import chats

    owner_id, problem = accounts.create_user(
        "Private Owner", "10", "CBSE", 10, "owner-pass-123",
        "Doctor", "Cricket", "Pizza")
    other_id, other_problem = accounts.create_user(
        "Different Student", "9", "ICSE", 9, "other-pass-123",
        "Engineer", "Football", "Mango")
    assert problem is None and owner_id
    assert other_problem is None and other_id

    owned = chats.create_chat(owner_id)
    saved = chats.save_chat(owner_id, owned["id"], [
        {"role": "user", "text": "This is private homework."},
        {"role": "bot", "data": {"result": {"answer": "private answer"}}},
    ])
    assert saved is not None
    assert chats.get_chat(owner_id, owned["id"])["messages"][0]["text"] == (
        "This is private homework.")

    # Guessing a valid chat ID never crosses the owner boundary.
    assert chats.get_chat(other_id, owned["id"]) is None
    assert chats.save_chat(other_id, owned["id"], [
        {"role": "user", "text": "attempted overwrite"},
    ]) is None
    assert chats.delete_chat(other_id, owned["id"]) is False
    assert chats.list_chats(other_id) == []
    # The owner's content is unchanged after every rejected operation.
    assert chats.get_chat(owner_id, owned["id"])["messages"][0]["text"] == (
        "This is private homework.")


def test_auth_ip_failures_are_shared_between_workers(
        isolated_db, monkeypatch):
    import security

    monkeypatch.setattr(security, "_AUTH_IP_LIMIT", 2)
    first_worker = create_app()
    second_worker = create_app()
    with first_worker.test_request_context(
            "/", environ_base={"REMOTE_ADDR": "198.51.100.24"}):
        assert security.auth_ip_throttled() is False
        security.record_auth_ip_failure()
        security.record_auth_ip_failure()
    with second_worker.test_request_context(
            "/", environ_base={"REMOTE_ADDR": "198.51.100.24"}):
        assert security.auth_ip_throttled() is True


def test_timed_out_ai_stages_cannot_create_unbounded_workers(monkeypatch):
    import threading
    import time
    import fallback

    slots = threading.BoundedSemaphore(1)
    monkeypatch.setattr(fallback, "_W212_STAGE_SLOTS", slots)
    release = threading.Event()
    started = threading.Event()
    result = {}

    def slow_stage():
        started.set()
        release.wait(2)

    caller = threading.Thread(target=lambda: result.setdefault(
        "value", fallback._w212_run_bounded(slow_stage, 0.1)))
    caller.start()
    assert started.wait(1)
    caller.join(1)
    assert result["value"] == (False, None)

    # The first call is still executing despite the caller timing out; a
    # second request must be refused instead of spawning another worker.
    assert fallback._w212_run_bounded(lambda: "extra", 0.1) == (False, None)
    release.set()
    deadline = time.monotonic() + 1
    while slots._value == 0 and time.monotonic() < deadline:
        time.sleep(0.01)
    assert fallback._w212_run_bounded(lambda: "ok", 0.5) == (True, "ok")
