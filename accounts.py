"""Student accounts for Ganitra (Wave 10) — stdlib only.

Suraj's sign-in design has NO phone number and NO email: a student
creates an account with his name, class, board, three "favourite
things" (goal, hobby, favourite) and a password. Later he logs in
with name + password; if he forgets the password, typing ANY ONE of
his three favourite things (matching what he wrote at sign-up) logs
him in and lets him set a new password.

Storage is a small SQLite database via the stdlib ``sqlite3``
module. The path comes from the GANITRA_DB_PATH environment
variable, defaulting to ``ganitra_users.db`` beside this file.

Deployment note: SQLite data is stored in one file. On a persistent
host such as PythonAnywhere, keep GANITRA_DB_PATH pointed at a
writable persistent location and back up that file before deployments
or path changes. The database must not be placed in a temporary directory.

Security: passwords and favourite answers are NEVER stored in
plain text. Each secret is hashed with hashlib.pbkdf2_hmac
(SHA-256, per-user random salt, 120k iterations) and verified with
hmac.compare_digest. Favourite answers are normalised before
hashing (lowercase, trim, collapse internal whitespace) so
"Cricket", "cricket" and "  Cricket  " all match.

Known limitation, by design of the no-phone/no-email identity: the
account key is the student's NAME (lowercased, whitespace
collapsed). Two different students with the exact same name cannot
both register — sign-up with an existing name is refused (never
overwritten) with a friendly message asking for a slightly
different name, e.g. "Aarav S.".
"""

import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import time
from pathlib import Path

_PBKDF2_ITERATIONS = 120_000
_SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name_key    TEXT NOT NULL UNIQUE,
    name        TEXT NOT NULL,
    class_text  TEXT NOT NULL,
    board_text  TEXT NOT NULL,
    class_num   INTEGER NOT NULL,
    board       TEXT NOT NULL DEFAULT 'other-state-board',
    pw_hash     TEXT NOT NULL,
    goal_hash   TEXT NOT NULL,
    hobby_hash  TEXT NOT NULL,
    fav_hash    TEXT NOT NULL,
    created_at  INTEGER NOT NULL
)
"""


def db_path():
    """Account DB path: GANITRA_DB_PATH env wins, else beside here."""
    env = os.environ.get("GANITRA_DB_PATH", "").strip()
    if env:
        return env
    return str(Path(__file__).with_name("ganitra_users.db"))


# Wave 17b (pen-test fix F1): SERVER-SIDE failed-login tracking.
# The Wave-10 lockout counter lived in the visitor's own session
# cookie, so discarding the cookie reset it — unlimited fresh
# batches of 8 guesses, and a guessed favourite answer means a
# full takeover (it also sets a new password). This table is the
# authoritative counter: one row per submitted name_key (the
# account need not exist — name-guessing is throttled too),
# shared by password login AND favourite recovery, persistent
# across sessions. After LOGIN_ATTEMPT_LIMIT cumulative failures
# the name_key is locked for LOGIN_LOCKOUT_SECONDS.
LOGIN_ATTEMPT_LIMIT = 8
LOGIN_LOCKOUT_SECONDS = 30 * 60

_LOGIN_SCHEMA = """
CREATE TABLE IF NOT EXISTS login_attempts (
    name_key     TEXT PRIMARY KEY,
    fails        INTEGER NOT NULL DEFAULT 0,
    locked_until INTEGER NOT NULL DEFAULT 0
)
"""


# Wave 12: the student's own profile photo (My Account page) lives
# in the same SQLite file — one row per account, replaced on every
# new upload. Created lazily here, the same pattern chats.py uses
# for its table, so older database files gain it automatically.
_PHOTO_SCHEMA = """
CREATE TABLE IF NOT EXISTS user_photos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL UNIQUE,
    data        BLOB NOT NULL,
    updated_at  INTEGER NOT NULL
)
"""


# Wave 382: Mistake Notebook rows for a signed-in student live in
# the DB, not only in the session cookie — a fat cookie (history +
# last result + 50 mistakes) crosses the 4,093-byte browser limit
# and the browser silently drops the whole Set-Cookie, so saved
# mistakes vanished. One row per (student, question, expected);
# re-missing the same question refreshes its row to newest.
_MISTAKES_SCHEMA = """
CREATE TABLE IF NOT EXISTS user_mistakes (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL,
    question    TEXT NOT NULL,
    expected    TEXT NOT NULL,
    given       TEXT NOT NULL DEFAULT '',
    topic       TEXT,
    source      TEXT NOT NULL DEFAULT '',
    created_at  INTEGER NOT NULL,
    UNIQUE(user_id, question, expected)
)
"""

# Persist assessment outcomes independently of the browser session.
_TEST_REPORTS_SCHEMA = """
CREATE TABLE IF NOT EXISTS user_test_reports (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id          INTEGER NOT NULL,
    score            INTEGER NOT NULL,
    total            INTEGER NOT NULL,
    remark_key       TEXT NOT NULL DEFAULT '',
    lost_topics_json TEXT NOT NULL DEFAULT '[]',
    chapter          TEXT,
    celebrate        INTEGER NOT NULL DEFAULT 0,
    created_at       INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_user_test_reports_user
    ON user_test_reports(user_id, id DESC);
"""


# Wave 14 (speed): hot-lookup indexes, created idempotently on
# every connect so old and new database files alike gain them.
# (users.name_key is already UNIQUE-indexed by the schema; these
# cover the photo lookup and make the intent explicit.)
_INDEXES = (
    "CREATE INDEX IF NOT EXISTS idx_users_name_key"
    " ON users(name_key)",
    "CREATE INDEX IF NOT EXISTS idx_users_email_norm"
    " ON users(lower(trim(email)))",
    "CREATE INDEX IF NOT EXISTS idx_user_photos_user"
    " ON user_photos(user_id)",
    "CREATE INDEX IF NOT EXISTS idx_user_mistakes_user"
    " ON user_mistakes(user_id, id DESC)",
)


def _connect():
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    # Wave 14: WAL mode — readers (menu stats, chat lists) no
    # longer block behind a writer (a chat save), and vice versa.
    # Harmless on :memory:/fresh files; re-asserting is a no-op
    # once set. Never let a pragma failure break the app.
    try:
        conn.execute("PRAGMA journal_mode=WAL")
    except sqlite3.Error:
        pass
    conn.execute(_SCHEMA)
    conn.execute(_LOGIN_SCHEMA)
    # Wave 305 (V2 menu): profile card fields — date of birth
    # and medium (Hindi/English). Added lazily so old DB files
    # gain them automatically; NULL until the student fills them.
    for _col in ("display_name", "email", "dob", "medium"):
        try:
            conn.execute(f"ALTER TABLE users ADD COLUMN {_col} TEXT")
        except Exception:
            pass
    conn.execute(_PHOTO_SCHEMA)
    conn.execute(_MISTAKES_SCHEMA)
    conn.executescript(_TEST_REPORTS_SCHEMA)
    for statement in _INDEXES:
        conn.execute(statement)
    # Username uniqueness is already enforced by users.name_key UNIQUE.
    # Guard email addresses case-insensitively without making startup
    # fail if an old database contains duplicate legacy email values.
    conn.execute("""
        CREATE TRIGGER IF NOT EXISTS users_email_unique_insert
        BEFORE INSERT ON users
        WHEN NEW.email IS NOT NULL AND trim(NEW.email) <> ''
         AND EXISTS (SELECT 1 FROM users
                     WHERE lower(trim(email)) = lower(trim(NEW.email)))
        BEGIN SELECT RAISE(ABORT, 'duplicate email'); END
    """)
    conn.execute("""
        CREATE TRIGGER IF NOT EXISTS users_email_unique_update
        BEFORE UPDATE OF email ON users
        WHEN NEW.email IS NOT NULL AND trim(NEW.email) <> ''
         AND EXISTS (SELECT 1 FROM users
                     WHERE id <> NEW.id
                       AND lower(trim(email)) = lower(trim(NEW.email)))
        BEGIN SELECT RAISE(ABORT, 'duplicate email'); END
    """)
    return conn


def init_db():
    """Wave 14: create the schema + indexes (and WAL) up front,
    called by the app's start-up warm-up so the first real
    request pays none of the setup cost."""
    conn = _connect()
    conn.close()


# ------------------------------------------------------------------ text
def normalise_name_key(name):
    """Account lookup key: lowercase, whitespace-collapsed name."""
    return re.sub(r"\s+", " ", str(name or "")).strip().lower()


def normalise_answer(value):
    """Favourite-answer normalisation, applied BOTH at sign-up and
    at favourite-login so the comparison is forgiving about case
    and spacing (and only about those)."""
    return re.sub(r"\s+", " ", str(value or "")).strip().lower()


def parse_class(value):
    """Accept "8", "Class 8", "8th", "class-8" -> 8. Only 6..12 are
    valid for Ganitra's first page; anything else returns None."""
    if value is None:
        return None
    match = re.search(r"\d{1,2}", str(value))
    if not match:
        return None
    number = int(match.group())
    return number if 6 <= number <= 12 else None


def board_slug_for(board_text):
    """Map the free-typed board name onto the Board Mode slugs
    (board_data.BOARDS). Suraj's rule: cbse->CBSE, icse->ICSE,
    mp->MP, rajasthan->Rajasthan, up->UP, else Other."""
    text = f" {normalise_answer(board_text)} "
    if "cbse" in text:
        return "cbse"
    if "icse" in text:
        return "icse"
    if " mp" in text or "madhya" in text:
        return "mp-board"
    if "rajasthan" in text or " rbse" in text:
        return "rajasthan-board"
    if " up" in text or "uttar" in text:
        return "up-board"
    return "other-state-board"


# ------------------------------------------------------------------ hash
def _hash_secret(secret):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", secret.encode("utf-8"), salt, _PBKDF2_ITERATIONS)
    return f"{salt.hex()}${digest.hex()}"


def _check_secret(secret, stored):
    try:
        salt_hex, digest_hex = stored.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
    except (ValueError, AttributeError):
        return False
    digest = hashlib.pbkdf2_hmac(
        "sha256", secret.encode("utf-8"), salt, _PBKDF2_ITERATIONS)
    return hmac.compare_digest(digest, expected)


# ------------------------------------------------------------------ CRUD
def get_user(name):
    """Fetch one account row (sqlite3.Row) by username, or None."""
    key = normalise_name_key(name)
    if not key:
        return None
    conn = _connect()
    try:
        return conn.execute(
            "SELECT * FROM users WHERE name_key = ?", (key,)).fetchone()
    finally:
        conn.close()


def get_user_by_login(login_id):
    """Resolve username first, then a unique email address.

    Display names are not login identifiers because they are not unique.
    Legacy duplicate emails are rejected as ambiguous rather than selecting
    an arbitrary account.
    """
    value = str(login_id or "").strip()
    if not value:
        return None
    user = get_user(value)
    if user is not None:
        return user
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT * FROM users WHERE lower(trim(COALESCE(email, ''))) = ? "
            "AND trim(COALESCE(email, '')) <> '' ORDER BY id LIMIT 2",
            (value.lower(),)).fetchall()
        return rows[0] if len(rows) == 1 else None
    finally:
        conn.close()


def create_user(name, class_text, board_text, class_num,
                password, goal, hobby, favourite, display_name=None, email=None):
    """Create an account.

    Returns (user_id, None) on success or (None, "exists") when the
    name is already taken — an existing account is NEVER
    overwritten by a new sign-up.
    """
    key = normalise_name_key(name)
    conn = _connect()
    try:
        for col in ("display_name", "email"):
            try:
                conn.execute(f"ALTER TABLE users ADD COLUMN {col} TEXT")
            except Exception:
                pass
        email_value = (str(email).strip().lower() if email else None)
        if conn.execute("SELECT 1 FROM users WHERE name_key = ?",
                        (key,)).fetchone():
            return None, "exists"
        if email_value and conn.execute(
                "SELECT 1 FROM users WHERE lower(trim(email)) = ? LIMIT 1",
                (email_value,)).fetchone():
            return None, "exists"
        try:
            cur = conn.execute(
                "INSERT INTO users (name_key, name, class_text, board_text,"
                " class_num, board, pw_hash, goal_hash, hobby_hash,"
                " fav_hash, created_at, display_name, email)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (key, re.sub(r"\s+", " ", str(name)).strip(),
                 str(class_text).strip(), str(board_text).strip(),
                 class_num, board_slug_for(board_text),
                 _hash_secret(password),
                 _hash_secret(normalise_answer(goal)),
                 _hash_secret(normalise_answer(hobby)),
                 _hash_secret(normalise_answer(favourite)),
                 int(time.time()),
                 (str(display_name).strip() if display_name else None),
                 email_value))
        except sqlite3.IntegrityError:
            return None, "exists"
        conn.commit()
        return cur.lastrowid, None
    finally:
        conn.close()


def verify_password(user, password):
    return _check_secret(str(password or ""), user["pw_hash"])


def verify_favourite(user, typed):
    """True when the typed text matches ANY ONE of the student's
    three favourite things (normalised both sides)."""
    answer = normalise_answer(typed)
    if len(answer) < 2:
        return False
    return any(_check_secret(answer, user[column])
               for column in ("goal_hash", "hobby_hash", "fav_hash"))


def update_password(user_id, new_password):
    conn = _connect()
    try:
        conn.execute("UPDATE users SET pw_hash = ? WHERE id = ?",
                     (_hash_secret(new_password), user_id))
        conn.commit()
    finally:
        conn.close()


# ------------------------------------------------- wave 17b login lockout
# Server-side failed-login tracking (see _LOGIN_SCHEMA). The app
# layer keys everything by the same normalised name_key used for
# account lookup; the helpers take that key as-is.

def is_locked(name_key):
    """True while name_key is inside its lockout window."""
    key = str(name_key or "")
    if not key:
        return False
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT locked_until FROM login_attempts"
            " WHERE name_key = ?", (key,)).fetchone()
        return bool(row and row["locked_until"] > int(time.time()))
    finally:
        conn.close()


def record_failed_login(name_key):
    """Count one more failed password/favourite attempt for
    name_key. Returns True when the name is locked afterwards
    (this failure reached LOGIN_ATTEMPT_LIMIT, or a lock was
    already running — a running lock is NOT extended by further
    attempts, so it always ends LOGIN_LOCKOUT_SECONDS after the
    failure that tripped it).

    Wave 46 (audit F2): when a lock has EXPIRED, its stale fail
    count is reset BEFORE this failure is counted. The old
    behaviour kept the count, so ONE failure after expiry
    re-locked instantly — and since a student's login name is
    public by design, anyone could keep a classmate locked out
    forever at the cost of ~1 request every 30 minutes. Now a
    fresh failure window starts at expiry: re-locking costs the
    full LOGIN_ATTEMPT_LIMIT failures again. (A successful login
    still clears the slate via clear_login_failures.)"""
    key = str(name_key or "")
    if not key:
        return False
    now = int(time.time())
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT fails, locked_until FROM login_attempts"
            " WHERE name_key = ?", (key,)).fetchone()
        fails = row["fails"] if row else 0
        locked_until = row["locked_until"] if row else 0
        if locked_until > now:
            return True
        if locked_until:
            # A lock exists but is in the past: it has expired,
            # so its fail count is stale — start a fresh window.
            fails = 0
            locked_until = 0
        fails += 1
        if fails >= LOGIN_ATTEMPT_LIMIT:
            locked_until = now + LOGIN_LOCKOUT_SECONDS
        conn.execute(
            "INSERT INTO login_attempts (name_key, fails,"
            " locked_until) VALUES (?, ?, ?)"
            " ON CONFLICT(name_key) DO UPDATE SET"
            " fails = excluded.fails,"
            " locked_until = excluded.locked_until",
            (key, fails, locked_until))
        conn.commit()
        return locked_until > now
    finally:
        conn.close()


def clear_login_failures(name_key):
    """Forget all recorded failures for name_key (called on any
    successful login, password or favourite)."""
    key = str(name_key or "")
    if not key:
        return
    conn = _connect()
    try:
        conn.execute("DELETE FROM login_attempts WHERE name_key = ?",
                     (key,))
        conn.commit()
    finally:
        conn.close()


# ------------------------------------------------------- wave 12 account
# My Account (Wave 12): the student can change EVERYTHING later —
# name, class, board, any of the 3 favourite things, the password
# (above), and add his own photo. Favourites stay write-only
# secrets: update_favourites replaces a hash; no function here ever
# returns a favourite's value.

_FAVOURITE_COLUMNS = {"goal": "goal_hash", "hobby": "hobby_hash",
                      "favourite": "fav_hash"}


def get_user_by_id(user_id):
    """Fetch one account row by primary key, or None."""
    if not user_id:
        return None
    conn = _connect()
    try:
        return conn.execute("SELECT * FROM users WHERE id = ?",
                            (user_id,)).fetchone()
    finally:
        conn.close()


def update_display_name(user_id, display_name):
    """Update profile display name without changing login username."""
    value = re.sub(r"\s+", " ", str(display_name or "")).strip()[:30]
    if not value:
        return False
    conn = _connect()
    try:
        conn.execute("UPDATE users SET display_name = ? WHERE id = ?",
                     (value, user_id))
        conn.commit()
        return True
    finally:
        conn.close()


def rename_user(user_id, new_name):
    """Change an account's login/display name.

    The name IS the login key, so a rename is refused (returns
    "exists") when ANOTHER account already owns the new name_key —
    the existing account is never touched. Returns None on success.
    """
    key = normalise_name_key(new_name)
    display = re.sub(r"\s+", " ", str(new_name)).strip()
    conn = _connect()
    try:
        clash = conn.execute(
            "SELECT id FROM users WHERE name_key = ? AND id != ?",
            (key, user_id)).fetchone()
        if clash:
            return "exists"
        conn.execute(
            "UPDATE users SET name_key = ?, name = ? WHERE id = ?",
            (key, display, user_id))
        conn.commit()
        return None
    finally:
        conn.close()


def update_profile(user_id, class_text, class_num, board_text,
                   dob=None, medium=None):
    """Update class + board (the typed texts stay for display; the
    board slug is re-derived exactly like at sign-up). Wave 305:
    dob (YYYY-MM-DD or empty) + medium ride along when given."""
    conn = _connect()
    try:
        conn.execute(
            "UPDATE users SET class_text = ?, class_num = ?,"
            " board_text = ?, board = ?, dob = ?, medium = ?"
            " WHERE id = ?",
            (str(class_text).strip(), class_num,
             str(board_text).strip(), board_slug_for(board_text),
             (str(dob).strip() or None) if dob is not None else None,
             (str(medium).strip() or None)
             if medium is not None else None,
             user_id))
        conn.commit()
    finally:
        conn.close()


def update_favourites(user_id, field, value):
    """Replace ONE favourite thing's hash (field is goal, hobby or
    favourite; anything else is ignored). The value is normalised
    and PBKDF2-hashed exactly like at sign-up — never stored raw."""
    column = _FAVOURITE_COLUMNS.get(field)
    if column is None:
        return
    conn = _connect()
    try:
        conn.execute(
            f"UPDATE users SET {column} = ? WHERE id = ?",
            (_hash_secret(normalise_answer(value)), user_id))
        conn.commit()
    finally:
        conn.close()


def set_photo(user_id, data_bytes):
    """Store (or replace) the student's profile photo bytes."""
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO user_photos (user_id, data, updated_at)"
            " VALUES (?, ?, ?)"
            " ON CONFLICT(user_id) DO UPDATE SET data = excluded.data,"
            " updated_at = excluded.updated_at",
            (user_id, sqlite3.Binary(bytes(data_bytes)),
             int(time.time())))
        conn.commit()
    finally:
        conn.close()


def get_photo(user_id):
    """The stored photo bytes for user_id, or None."""
    if not user_id:
        return None
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT data FROM user_photos WHERE user_id = ?",
            (user_id,)).fetchone()
        return bytes(row["data"]) if row else None
    finally:
        conn.close()


def delete_photo(user_id):
    conn = _connect()
    try:
        conn.execute("DELETE FROM user_photos WHERE user_id = ?",
                     (user_id,))
        conn.commit()
    finally:
        conn.close()


def _chat_rows(user_id):
    """All of the user's stored chat threads (parsed message lists).

    The chats table belongs to chats.py and is created lazily by
    it; before the first chat exists there may be no table at all,
    so a missing table simply means zero (never an error)."""
    import json as _json

    conn = _connect()
    try:
        exists = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table'"
            " AND name = 'chats'").fetchone()
        if not exists:
            return []
        rows = conn.execute(
            "SELECT messages_json FROM chats WHERE user_id = ?",
            (user_id,)).fetchall()
    except sqlite3.Error:
        return []
    finally:
        conn.close()
    threads = []
    for row in rows:
        try:
            data = _json.loads(row["messages_json"] or "[]")
        except (ValueError, TypeError):
            data = []
        if isinstance(data, list):
            threads.append(data)
    return threads


def _chats_fast_count(user_id, aggregate):
    """Wave 48: one indexed aggregate over the chats table —
    ``aggregate`` is a SQL expression over a chats row. Returns
    None when the fast path cannot answer (no chats table, or
    the expression needs a column this database predates), so
    the caller can fall back to the legacy thread parse."""
    conn = _connect()
    try:
        exists = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table'"
            " AND name = 'chats'").fetchone()
        if not exists:
            return 0
        if aggregate in ("user_turns", "solved_turns"):
            cols = {row[1] for row in
                    conn.execute("PRAGMA table_info(chats)")}
            if aggregate not in cols:
                return None
            sql = ("SELECT COALESCE(SUM(" + aggregate + "), 0)"
                   " FROM chats WHERE user_id = ?")
        else:
            sql = "SELECT COUNT(*) FROM chats WHERE user_id = ?"
        row = conn.execute(sql, (user_id,)).fetchone()
        return int(row[0])
    except sqlite3.Error:
        return None
    finally:
        conn.close()


# Wave 233: the ONE canonical "served answer" taxonomy for a
# stored bot record, shared by the menu stats counter
# (solved_count below) and the My Progress page
# (progress.is_answered delegates here) so the two surfaces
# can never disagree again. A bot result answered the
# student's OWN question when it is: a plain solver result
# (fallback_kind None), the verified bank's exact match, an
# AI brain's answer to the question itself (gemini / groq /
# openrouter), a salvage solve of the maths part, or a
# topics / mcq concept answer. Everything else — "not_found",
# "similar", "guide", greetings, plain one-liners, and the
# generic concepts.py card (fallback_kind "concept" without a
# topics/mcq source — a guide, not an answer) — is NOT an
# answer. Wave 233 adds "openrouter" to the Wave-89 list: an
# OpenRouter leg's verified answer is a served answer exactly
# like the other two legs', and the old list silently
# excluded it.
_ANSWERED_KINDS = ("bank", "gemini", "groq", "openrouter",
                   "salvage")


def _result_is_answered(result):
    """The taxonomy above, applied to ONE solve result dict."""
    if not isinstance(result, dict):
        return False
    if not str(result.get("answer") or "").strip():
        return False
    if result.get("plain_reply") or result.get("plain"):
        return False
    kind = result.get("fallback_kind")
    if kind is None:
        return True
    if kind in _ANSWERED_KINDS:
        return True
    if result.get("source") in ("topics", "mcq"):
        return True
    return False


def is_answered_result(data):
    """True when one stored bot record served an answer to
    the student's own question (see the taxonomy above).

    The record's ``data`` is the /api/solve PAYLOAD in the
    live client flow ({"ok": ..., "result": {...}} — the
    client stores the whole response in the thread); older
    and test records may carry the bare result dict instead.
    Both shapes are judged by the same taxonomy — the pre-233
    code read result-level keys (fallback_kind, plain) off
    the payload's top level, where they never live, so every
    payload (greetings, not-found lines, even the unsolvable
    error card) counted as "answered". An unsolvable / error
    payload never counts."""
    if not isinstance(data, dict):
        return False
    result = data.get("result")
    if isinstance(result, dict):
        if data.get("unsolvable"):
            return False
        return _result_is_answered(result)
    if data.get("unsolvable") or data.get("ok") is False:
        return False
    return _result_is_answered(data)


def questions_count(user_id):
    """How many questions the student has asked across ALL his
    saved chats (stored user turns). Feeds the menu stats line.

    Wave 48: answered by one indexed SUM over the per-chat
    user_turns counters chats.py maintains at save time — no
    thread is parsed. The legacy parse below remains only as a
    fallback for a database whose chats table predates the
    counter column (chats.py backfills it on first connect)."""
    fast = _chats_fast_count(user_id, "user_turns")
    if fast is not None:
        return fast
    return sum(1 for thread in _chat_rows(user_id) for msg in thread
               if isinstance(msg, dict) and msg.get("role") == "user"
               and str(msg.get("text") or "").strip())


def solved_count(user_id):
    """How many questions Ganitra has actually SOLVED for the
    student — the number behind the menu's "{count} questions
    solved" line.

    Wave 233 root fix: the line used to be fed by
    questions_count (user turns ASKED — greetings, follow-ups
    and unsolved questions included), so the "solved" number
    never matched the answers the student had actually been
    served. The definition now: one solved question is one
    stored bot record in the student's OWN chats that served
    an answer (is_answered_result). Same Wave-48 fast path as
    questions_count — one indexed SUM over the per-chat
    solved_turns counters chats.py maintains at save time —
    with the thread parse as the fallback for a database whose
    chats table predates the counter column."""
    fast = _chats_fast_count(user_id, "solved_turns")
    if fast is not None:
        return fast
    return sum(1 for thread in _chat_rows(user_id) for msg in thread
               if isinstance(msg, dict) and msg.get("role") == "bot"
               and is_answered_result(msg.get("data")))


def chats_count(user_id):
    """How many chats the student has (menu stats line).

    Wave 48: a plain COUNT(*) — the old code parsed every stored
    thread just to count the rows."""
    # Khaali (bina sawal wali) chats count me nahi — Recents
    # me bhi wahi dikhti hai jinme sawal hai, dono match karein.
    try:
        conn = sqlite3.connect(db_path())
        try:
            row = conn.execute(
                "SELECT COUNT(*) FROM chats WHERE user_id = ?"
                " AND user_turns > 0", (user_id,)).fetchone()
            return int(row[0]) if row else 0
        finally:
            conn.close()
    except sqlite3.Error:
        pass
    return sum(1 for thread in _chat_rows(user_id)
               if any(isinstance(m, dict)
                      and m.get("role") == "user"
                      and str(m.get("text") or "").strip()
                      for m in thread))


# ------------------------------------------------- wave 382 mistakes
def save_mistakes(user_id, entries, limit=50):
    """Persist wrong rows for a signed-in student, newest first
    on read. `entries` are dicts with question/expected/given/
    topic/source (newest first). Keeps only the newest `limit`."""
    if not user_id or not entries:
        return
    now = int(time.time())
    conn = _connect()
    try:
        # Oldest of the batch first so row ids order newest last.
        for e in reversed(entries):
            question = str(e.get("question") or "").strip()
            expected = str(e.get("expected") or "").strip()
            if not question or not expected:
                continue
            # Delete + insert (not upsert): a re-missed question
            # gets a fresh row id, so it reads as newest and is
            # never the row pruned by the limit below.
            conn.execute(
                "DELETE FROM user_mistakes WHERE user_id = ?"
                " AND question = ? AND expected = ?",
                (user_id, question, expected))
            conn.execute(
                "INSERT INTO user_mistakes (user_id, question,"
                " expected, given, topic, source, created_at)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                (user_id, question, expected,
                 str(e.get("given") or ""),
                 e.get("topic"), str(e.get("source") or ""), now))
        conn.execute(
            "DELETE FROM user_mistakes WHERE user_id = ? AND id"
            " NOT IN (SELECT id FROM user_mistakes"
            " WHERE user_id = ? ORDER BY id DESC LIMIT ?)",
            (user_id, user_id, int(limit)))
        conn.commit()
    finally:
        conn.close()


def list_mistakes(user_id, limit=50):
    """Newest-first mistake rows for one student (dicts)."""
    if not user_id:
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT question, expected, given, topic, source"
            " FROM user_mistakes WHERE user_id = ?"
            " ORDER BY id DESC LIMIT ?",
            (user_id, int(limit))).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def clear_mistakes(user_id):
    if not user_id:
        return
    conn = _connect()
    try:
        conn.execute("DELETE FROM user_mistakes WHERE user_id = ?",
                     (user_id,))
        conn.commit()
    finally:
        conn.close()


# ------------------------------------------------- persistent assessments
def save_test_report(user_id, report):
    """Persist one graded test for the owning student only."""
    if not user_id or not isinstance(report, dict):
        return None
    try:
        score = max(0, int(report.get("score", 0)))
        total = max(0, int(report.get("total", 0)))
    except (TypeError, ValueError):
        return None
    if total <= 0 or score > total:
        return None
    lost = report.get("lost_topics") or []
    if not isinstance(lost, list):
        lost = []
    lost_json = json.dumps(
        [str(item)[:120] for item in lost[:30]],
        ensure_ascii=False, separators=(",", ":"))
    conn = _connect()
    try:
        cur = conn.execute(
            "INSERT INTO user_test_reports "
            "(user_id, score, total, remark_key, lost_topics_json, "
            "chapter, celebrate, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (int(user_id), score, total,
             str(report.get("remark_key") or "")[:80],
             lost_json, str(report.get("chapter") or "")[:120] or None,
             1 if report.get("celebrate") else 0, int(time.time())))
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def list_test_reports(user_id, limit=20):
    """Newest-first assessment history scoped to one account."""
    if not user_id:
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT score, total, remark_key, lost_topics_json, chapter, "
            "celebrate, created_at FROM user_test_reports "
            "WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (int(user_id), max(1, min(int(limit), 100)))).fetchall()
        out = []
        for row in rows:
            item = dict(row)
            try:
                item["lost_topics"] = json.loads(
                    item.pop("lost_topics_json") or "[]")
            except (TypeError, ValueError):
                item["lost_topics"] = []
            item["celebrate"] = bool(item["celebrate"])
            out.append(item)
        return out
    finally:
        conn.close()


def count_test_stars(user_id):
    """Number of persisted assessments at or above the 80% threshold."""
    if not user_id:
        return 0
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT COALESCE(SUM(celebrate), 0) "
            "FROM user_test_reports WHERE user_id = ?",
            (int(user_id),)).fetchone()
        return int(row[0] or 0)
    finally:
        conn.close()
