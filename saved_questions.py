"""Per-student manually saved chat solutions."""
import sqlite3
import time

import accounts

_SCHEMA = """
CREATE TABLE IF NOT EXISTS saved_questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    topic TEXT NOT NULL DEFAULT '',
    created_at INTEGER NOT NULL,
    UNIQUE(user_id, question, answer)
);
CREATE INDEX IF NOT EXISTS idx_saved_questions_user
    ON saved_questions(user_id, created_at DESC, id DESC);
"""


def _connect():
    conn = sqlite3.connect(accounts.db_path())
    conn.row_factory = sqlite3.Row
    conn.executescript(_SCHEMA)
    return conn


def save_question(user_id, question, answer, topic=""):
    question = str(question or "").strip()[:2000]
    answer = str(answer or "").strip()[:12000]
    topic = str(topic or "").strip()[:120]
    if not user_id or not question or not answer:
        return False
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO saved_questions "
            "(user_id, question, answer, topic, created_at) "
            "VALUES (?, ?, ?, ?, ?) "
            "ON CONFLICT(user_id, question, answer) DO UPDATE SET "
            "topic = excluded.topic, created_at = excluded.created_at",
            (user_id, question, answer, topic, int(time.time())))
        conn.commit()
        return True
    finally:
        conn.close()


def list_saved_questions(user_id, limit=100):
    if not user_id:
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT id, question, answer, topic, created_at "
            "FROM saved_questions WHERE user_id = ? "
            "ORDER BY created_at DESC, id DESC LIMIT ?",
            (user_id, int(limit))).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def delete_saved_question(user_id, saved_id):
    if not user_id or not saved_id:
        return False
    conn = _connect()
    try:
        cur = conn.execute(
            "DELETE FROM saved_questions WHERE user_id = ? AND id = ?",
            (user_id, saved_id))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()
