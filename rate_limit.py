"""Shared, bounded SQLite rate limiting for multi-worker deployments.

Counters live beside student data so workers/processes on the same persistent
database enforce one budget. Only a one-way client digest is stored.
"""
import hashlib
import os
import sqlite3
import threading
import time
from pathlib import Path

_CLEANUP_LOCK = threading.Lock()
_CALLS = 0


def _db_path():
    configured = os.environ.get("GANITRA_DB_PATH", "").strip()
    return configured or str(Path(__file__).with_name("ganitra_users.db"))


def allow_request(scope, identity, limit, window_seconds=60):
    """Atomically consume one request from a rolling-window budget.

    Returns True when allowed. Raises sqlite3.Error when persistent storage is
    unavailable; callers deliberately fail open so a limiter outage never
    blocks a student's learning request.
    """
    global _CALLS
    limit = int(limit)
    window = max(1.0, float(window_seconds))
    if limit <= 0:
        return True
    digest = hashlib.sha256(
        (str(scope) + ":" + str(identity)).encode("utf-8")
    ).hexdigest()
    now = time.time()
    conn = sqlite3.connect(_db_path(), timeout=2.0)
    try:
        conn.execute("PRAGMA busy_timeout=2000")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS request_rate_limits ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT,"
            "scope TEXT NOT NULL, client_hash TEXT NOT NULL,"
            "occurred_at REAL NOT NULL)")
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_request_rate_window "
            "ON request_rate_limits(scope, client_hash, occurred_at)")
        conn.execute("BEGIN IMMEDIATE")
        count = conn.execute(
            "SELECT COUNT(*) FROM request_rate_limits "
            "WHERE scope = ? AND client_hash = ? AND occurred_at > ?",
            (str(scope), digest, now - window)).fetchone()[0]
        if count >= limit:
            allowed = False
        else:
            conn.execute(
                "INSERT INTO request_rate_limits "
                "(scope, client_hash, occurred_at) VALUES (?, ?, ?)",
                (str(scope), digest, now))
            allowed = True
        _CALLS += 1
        if _CALLS % 128 == 0:
            # Bound database growth even when many one-off IPs appear.
            conn.execute(
                "DELETE FROM request_rate_limits WHERE occurred_at <= ?",
                (now - window,))
        conn.commit()
        return allowed
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
