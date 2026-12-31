"""Persistent active-study time for authenticated Ganitra accounts.

A tab sends a heartbeat once per minute only while visible and recently
active. The server accepts only short consecutive intervals, so a browser
left idle or hidden does not accumulate unlimited study time.
"""
import re
import sqlite3
import time

import accounts

_MAX_INTERVAL_SECONDS = 90
_SCHEMA = """
CREATE TABLE IF NOT EXISTS user_study_sessions (
    user_id INTEGER NOT NULL,
    session_key TEXT NOT NULL,
    started_at INTEGER NOT NULL,
    last_seen_at INTEGER NOT NULL,
    study_seconds INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (user_id, session_key)
);
CREATE INDEX IF NOT EXISTS idx_user_study_sessions_user
    ON user_study_sessions(user_id);
"""


def _connect():
    conn = sqlite3.connect(accounts.db_path(), timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout=10000")
    conn.executescript(_SCHEMA)
    return conn


def heartbeat(user_id, session_key, now=None):
    """Record one authenticated tab heartbeat and return account totals."""
    if not user_id:
        raise ValueError("user_id is required")
    if (not isinstance(session_key, str)
            or not re.fullmatch(r"[A-Za-z0-9_-]{16,100}", session_key)):
        raise ValueError("invalid session_key")
    now = int(time.time() if now is None else now)
    conn = _connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        row = conn.execute(
            "SELECT last_seen_at, study_seconds FROM user_study_sessions "
            "WHERE user_id = ? AND session_key = ?",
            (int(user_id), session_key)).fetchone()
        if row is None:
            conn.execute(
                "INSERT INTO user_study_sessions "
                "(user_id, session_key, started_at, last_seen_at, study_seconds) "
                "VALUES (?, ?, ?, ?, 0)",
                (int(user_id), session_key, now, now))
        else:
            gap = now - int(row["last_seen_at"])
            added = gap if 0 < gap <= _MAX_INTERVAL_SECONDS else 0
            conn.execute(
                "UPDATE user_study_sessions SET last_seen_at = ?, "
                "study_seconds = study_seconds + ? "
                "WHERE user_id = ? AND session_key = ?",
                (now, added, int(user_id), session_key))
        conn.commit()
        return summary(user_id, conn=conn)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def summary(user_id, conn=None):
    """Return persisted study seconds/minutes for one account only."""
    if not user_id:
        return {"study_seconds": 0, "study_minutes": 0}
    owns_connection = conn is None
    conn = _connect() if owns_connection else conn
    try:
        row = conn.execute(
            "SELECT COALESCE(SUM(study_seconds), 0) AS seconds "
            "FROM user_study_sessions WHERE user_id = ?",
            (int(user_id),)).fetchone()
        seconds = int(row["seconds"] or 0)
        return {
            "study_seconds": seconds,
            "study_minutes": seconds // 60,
        }
    finally:
        if owns_connection:
            conn.close()
