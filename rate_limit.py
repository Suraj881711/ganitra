"""Shared, bounded SQLite rate limiting for multi-worker deployments.

Counters live beside student data so workers/processes on the same persistent
database enforce one budget. Only a one-way client digest is stored.
"""
import hashlib
import os
import sqlite3
import time
from pathlib import Path

_CALLS = 0


def _db_path():
    configured = os.environ.get("GANITRA_DB_PATH", "").strip()
    return configured or str(Path(__file__).with_name("ganitra_users.db"))


def _identity_hash(scope, identity):
    return hashlib.sha256(
        (str(scope) + ":" + str(identity)).encode("utf-8")
    ).hexdigest()


def _connect():
    conn = sqlite3.connect(_db_path(), timeout=2.0)
    conn.execute("PRAGMA busy_timeout=2000")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS request_rate_limits ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "scope TEXT NOT NULL, client_hash TEXT NOT NULL,"
        "occurred_at REAL NOT NULL)")
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_request_rate_window "
        "ON request_rate_limits(scope, client_hash, occurred_at)")
    return conn


def _cleanup(conn, now, window):
    global _CALLS
    _CALLS += 1
    if _CALLS % 128 == 0:
        conn.execute(
            "DELETE FROM request_rate_limits WHERE occurred_at <= ?",
            (now - max(900.0, window),))


def allow_request(scope, identity, limit, window_seconds=60):
    """Atomically consume one request from a rolling-window budget."""
    limit = int(limit)
    window = max(1.0, float(window_seconds))
    if limit <= 0:
        return True
    digest = _identity_hash(scope, identity)
    now = time.time()
    conn = _connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        count = conn.execute(
            "SELECT COUNT(*) FROM request_rate_limits "
            "WHERE scope = ? AND client_hash = ? AND occurred_at > ?",
            (str(scope), digest, now - window)).fetchone()[0]
        allowed = count < limit
        if allowed:
            conn.execute(
                "INSERT INTO request_rate_limits "
                "(scope, client_hash, occurred_at) VALUES (?, ?, ?)",
                (str(scope), digest, now))
        _cleanup(conn, now, window)
        conn.commit()
        return allowed
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def count_events(scope, identity, window_seconds):
    """Count recent events for an identity without storing its raw value."""
    now = time.time()
    digest = _identity_hash(scope, identity)
    conn = _connect()
    try:
        return conn.execute(
            "SELECT COUNT(*) FROM request_rate_limits "
            "WHERE scope = ? AND client_hash = ? AND occurred_at > ?",
            (str(scope), digest, now - max(1.0, float(window_seconds)))
        ).fetchone()[0]
    finally:
        conn.close()


def record_event(scope, identity, window_seconds=900):
    """Persist a failure event shared by all workers using this database."""
    now = time.time()
    digest = _identity_hash(scope, identity)
    conn = _connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute(
            "INSERT INTO request_rate_limits "
            "(scope, client_hash, occurred_at) VALUES (?, ?, ?)",
            (str(scope), digest, now))
        _cleanup(conn, now, window_seconds)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
