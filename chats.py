"""Per-account chat threads for Ganitra (Wave 11) — stdlib only.

Suraj's approved multi-chat design (from his own Brave-browser
screenshot): a signed-in student can keep MANY chats, like browser
tabs. Tapping the plain "+" at the far right of the chat top bar
opens the all-chats view (count chip, "Search your chats", a
2-column grid of preview cards, a big blue "+" for a new chat,
and a ⋮ menu with "Close all chats"); each card opens its chat.

Storage lives in the SAME SQLite file as the Wave-10 accounts
(accounts.db_path()): one extra table,
``chats(id, user_id, title, messages_json, created_at,
updated_at)``, created lazily here so accounts.py needs no
changes. Every query is scoped by user_id — a chat is only ever
visible to the account that owns it.

A chat's thread is stored as a JSON list of portable message
records (see index.html): user turns keep the question text,
bot turns keep the SOLVE RESPONSE object (the same payload
/api/solve returns), so reopening a chat re-renders exactly the
bubbles the student saw. Failed (unsolvable) turns are stored too
and re-render as the friendly error card (without its Retry
button — the question is already in the box workflow).

Titles: a chat is "New chat" until its first question lands; the
title then becomes that first question (trimmed). Mirrors the
client-side derivation so list views agree everywhere.
"""

import difflib
import json
import os
import re
import sqlite3
import time

import accounts

_SCHEMA = """
CREATE TABLE IF NOT EXISTS chats (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL,
    title       TEXT NOT NULL DEFAULT '',
    messages_json TEXT NOT NULL DEFAULT '[]',
    created_at  INTEGER NOT NULL,
    updated_at  INTEGER NOT NULL
)
"""

# A thread holds at most this many stored turns; older ones are
# dropped from the front on save (the live page keeps its own
# scrollback — this cap only bounds the saved copy).
MAX_MESSAGES = 200
# Bounds for one saved thread, so a runaway client cannot fill
# the DB: messages JSON is capped at ~2 MB per chat.
MAX_MESSAGES_BYTES = 2_000_000
TITLE_LIMIT = 80


# Wave 14 (speed): every chat query is scoped by user_id (list,
# get, save, delete, menu stats) — index it, plus the
# (user_id, updated_at) pair behind the most-recent-first list.
# Messages live INSIDE the chats row (messages_json), so these
# two indexes are also the message lookups' hot path.
_INDEXES = (
    "CREATE INDEX IF NOT EXISTS idx_chats_user"
    " ON chats(user_id)",
    "CREATE INDEX IF NOT EXISTS idx_chats_user_updated"
    " ON chats(user_id, updated_at)",
)


def _connect():
    conn = sqlite3.connect(accounts.db_path())
    conn.row_factory = sqlite3.Row
    # Wave 14: WAL, same reasoning as accounts._connect.
    try:
        conn.execute("PRAGMA journal_mode=WAL")
    except sqlite3.Error:
        pass
    conn.execute(_SCHEMA)
    for statement in _INDEXES:
        conn.execute(statement)
    _ensure_user_turns_column(conn)
    _ensure_solved_turns_column(conn)
    return conn


def _user_turns(messages):
    """How many stored turns in a thread are the student's own
    (role == "user") — the number accounts.questions_count sums."""
    return sum(1 for m in messages or []
               if isinstance(m, dict) and m.get("role") == "user"
               and str(m.get("text") or "").strip())


def _solved_turns(messages):
    """How many stored bot turns in a thread served an answer
    (accounts.is_answered_result) — the number
    accounts.solved_count sums (Wave 233)."""
    return sum(1 for m in messages or []
               if isinstance(m, dict) and m.get("role") == "bot"
               and accounts.is_answered_result(m.get("data")))


def _ensure_user_turns_column(conn):
    """Wave 48: per-chat counter of stored user turns, kept so
    accounts.questions_count is one indexed SUM instead of a
    full JSON parse of every thread. The column is added (and
    backfilled from the stored threads, exactly once) the first
    time a database created before this wave is opened; after
    that, save_chat maintains it on every write, and deleting a
    chat removes its count with the row — no counter drift.
    Runs on every connect as a single PRAGMA probe; the ALTER +
    backfill happen only when the column is missing."""
    cols = {row[1] for row in conn.execute("PRAGMA table_info(chats)")}
    if "user_turns" in cols:
        return
    conn.execute(
        "ALTER TABLE chats ADD COLUMN user_turns"
        " INTEGER NOT NULL DEFAULT 0")
    rows = conn.execute("SELECT id, messages_json FROM chats").fetchall()
    for row in rows:
        conn.execute(
            "UPDATE chats SET user_turns = ? WHERE id = ?",
            (_user_turns(_parse_messages(row["messages_json"])),
             row["id"]))
    conn.commit()


def _ensure_solved_turns_column(conn):
    """Wave 233: per-chat counter of bot turns that served an
    answer, kept so accounts.solved_count is one indexed SUM
    (the Wave-48 pattern, mirrored from user_turns). Added and
    backfilled from the stored threads exactly once, the first
    time a pre-233 database is opened; after that save_chat
    maintains it on every write."""
    cols = {row[1] for row in conn.execute("PRAGMA table_info(chats)")}
    if "solved_turns" in cols:
        return
    conn.execute(
        "ALTER TABLE chats ADD COLUMN solved_turns"
        " INTEGER NOT NULL DEFAULT 0")
    rows = conn.execute("SELECT id, messages_json FROM chats").fetchall()
    for row in rows:
        conn.execute(
            "UPDATE chats SET solved_turns = ? WHERE id = ?",
            (_solved_turns(_parse_messages(row["messages_json"])),
             row["id"]))
    conn.commit()


def init_db():
    """Wave 14: create the chats table + indexes up front (the
    app's start-up warm-up calls this)."""
    conn = _connect()
    conn.close()


def _now():
    return int(time.time())



# Wave 380: Recents generic na dikhe — "Learn step by step" /
# chip label jaisi follow-up line chat ka naam nahi hai; asal
# sawal hi title/preview hoga. Sirf pura message generic ho
# tabhi skip (sawal ke saath "step by step batao" wala asal
# sawal kabhi skip nahi hoga).
_GENERIC_TURN = re.compile(
    r"^(learn step by step|full solution( page)?|seekh ke solve karo|"
    r"सीखकर हल करो|ধাপে ধাপে শেখো|पायरीपायरीने शिका|"
    r"படிப்படியாகக் கற்கவும்|దశలవారీగా నేర్చుకో|"
    r"give one more example|give a small test on this topic|"
    r"explain more simply|ek aur example do|isi topic ka chhota test do|"
    r"aur asaan me samjhao|एक और उदाहरण दो|इसी topic का छोटा test दो|"
    r"और आसान में समझाओ|samjhao|samjha do|step by step( batao| samjhao)?|"
    r"hint do|agla step|next step|jawab bata do|answer batao|"
    r"aur batao|more methods?|teacher'?s advice)[\s?.!।›→-]*$",
    re.IGNORECASE)


def _is_generic_turn(text):
    return bool(_GENERIC_TURN.match(
        " ".join(str(text or "").split())))


def _title_for(messages):
    """Derive a chat title from its thread: the first user
    question, whitespace-collapsed and trimmed to TITLE_LIMIT."""
    fallback = ""
    for msg in messages or []:
        if isinstance(msg, dict) and msg.get("role") == "user":
            text = " ".join(str(msg.get("text", "")).split())
            if text and not fallback:
                fallback = text
            if text and not _is_generic_turn(text):
                return text[:TITLE_LIMIT]
    return fallback[:TITLE_LIMIT]


def _parse_messages(raw):
    try:
        data = json.loads(raw or "[]")
    except (ValueError, TypeError):
        return []
    if not isinstance(data, list):
        return []
    return [m for m in data if isinstance(m, dict)]


def _row_to_chat(row, with_messages=False):
    messages = _parse_messages(row["messages_json"])
    chat = {
        "id": row["id"],
        "title": row["title"] or _title_for(messages),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
        "message_count": len(messages),
    }
    if with_messages:
        chat["messages"] = messages
    else:
        # Card preview (Wave 11 all-chats view): first question +
        # first bot answer text, extracted here so the client
        # never has to download whole threads just to draw cards.
        first_q = ""
        first_a = ""
        for msg in messages:
            role = msg.get("role")
            if role == "user" and not first_q:
                _t = str(msg.get("text", "")).strip()
                if _t and not _is_generic_turn(_t):
                    first_q = _t
            elif role == "bot":
                data = msg.get("data") or {}
                result = data.get("result") or {}
                first_a = str(result.get("answer", ""))
                if first_a:
                    break
        chat["first_question"] = first_q
        # Wave 305 (V2 Recents): last question preview, so the
        # menu shows the latest activity, not the first.
        last_q = ""
        _generic_q = ""
        for msg in reversed(messages):
            if (msg.get("role") == "user"
                    and str(msg.get("text") or "").strip()):
                _t = str(msg.get("text", "")).strip()
                if _is_generic_turn(_t):
                    _generic_q = _generic_q or _t
                    continue
                last_q = _t
                break
        last_q = last_q or _generic_q
        if not first_q:
            first_q = last_q
        chat["last_question"] = last_q
        chat["first_answer"] = first_a
    return chat


def list_chats(user_id):
    """All chats owned by user_id, most recently updated first."""
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT * FROM chats WHERE user_id = ?"
            " ORDER BY updated_at DESC, id DESC",
            (user_id,)).fetchall()
        return [_row_to_chat(row) for row in rows]
    finally:
        conn.close()


def create_chat(user_id):
    # User-check fix: baar-baar New chat/reload se khaali chats
    # ka dher na lage — pehle se khaali chat hai toh wahi reuse.
    existing = [c for c in list_chats(user_id)
                if not (c.get("first_question")
                        or c.get("last_question"))]
    if existing:
        return get_chat(user_id, existing[0]["id"])
    now = _now()
    conn = _connect()
    try:
        cur = conn.execute(
            "INSERT INTO chats (user_id, title, messages_json,"
            " created_at, updated_at) VALUES (?, '', '[]', ?, ?)",
            (user_id, now, now))
        conn.commit()
        chat_id = cur.lastrowid
    finally:
        conn.close()
    return get_chat(user_id, chat_id)


def get_chat(user_id, chat_id):
    """One chat (with messages) — only when it belongs to
    user_id; otherwise None (ownership is never negotiable)."""
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT * FROM chats WHERE id = ? AND user_id = ?",
            (chat_id, user_id)).fetchone()
        return _row_to_chat(row, with_messages=True) if row else None
    finally:
        conn.close()


def _message_signature(message):
    """Stable message identity for preserving first-seen timestamps."""
    return json.dumps(
        {key: value for key, value in message.items()
         if key != "created_at"},
        ensure_ascii=False, sort_keys=True, separators=(",", ":"),
        default=str)


def _stamp_message_timestamps(messages, previous_messages, now):
    """Stamp new messages and preserve timestamps for unchanged turns."""
    new_messages = [dict(message) for message in messages]
    old_messages = [dict(message) for message in previous_messages]
    old_signatures = [_message_signature(message)
                      for message in old_messages]
    new_signatures = [_message_signature(message)
                      for message in new_messages]
    preserved = {}
    matcher = difflib.SequenceMatcher(
        a=old_signatures, b=new_signatures, autojunk=False)
    for old_start, new_start, size in matcher.get_matching_blocks():
        for offset in range(size):
            stamp = old_messages[old_start + offset].get("created_at")
            if isinstance(stamp, int) and stamp > 0:
                preserved[new_start + offset] = stamp
    for index, message in enumerate(new_messages):
        message["created_at"] = preserved.get(index, now)
    return new_messages


def save_chat(user_id, chat_id, messages):
    """Replace a chat's thread (whole-thread save, matching the
    client's debounced save-on-change). Returns the chat dict,
    or None when the chat does not belong to user_id. The title
    is re-derived from the first question on every save."""
    if not isinstance(messages, list):
        return None
    messages = [m for m in messages if isinstance(m, dict)]
    messages = messages[-MAX_MESSAGES:]
    payload = json.dumps(messages, ensure_ascii=False)
    if len(payload.encode("utf-8")) > MAX_MESSAGES_BYTES:
        return None
    title = _title_for(messages)
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT messages_json FROM chats WHERE id = ? AND user_id = ?",
            (chat_id, user_id)).fetchone()
        if row is None:
            return None
        previous = _parse_messages(row["messages_json"])
        now = _now()
        messages = _stamp_message_timestamps(messages, previous, now)
        payload = json.dumps(messages, ensure_ascii=False)
        if len(payload.encode("utf-8")) > MAX_MESSAGES_BYTES:
            return None
        cur = conn.execute(
            "UPDATE chats SET messages_json = ?, title = ?,"
            " user_turns = ?, solved_turns = ?, updated_at = ?"
            " WHERE id = ? AND user_id = ?",
            (payload, title, _user_turns(messages),
             _solved_turns(messages), now, chat_id, user_id))
        conn.commit()
        if cur.rowcount == 0:
            return None
    finally:
        conn.close()
    return get_chat(user_id, chat_id)


def delete_chat(user_id, chat_id):
    """Delete one owned chat; True when a row was removed."""
    conn = _connect()
    try:
        cur = conn.execute(
            "DELETE FROM chats WHERE id = ? AND user_id = ?",
            (chat_id, user_id))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def delete_all_chats(user_id):
    """Close ALL of the student's chats (the ⋮ menu action)."""
    conn = _connect()
    try:
        cur = conn.execute(
            "DELETE FROM chats WHERE user_id = ?", (user_id,))
        conn.commit()
        return cur.rowcount
    finally:
        conn.close()
