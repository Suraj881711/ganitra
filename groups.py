"""Group Study for Ganitra (Wave 213) — stdlib only.

Suraj's design (21–22 Nov 2026): groups live inside the menu,
nowhere else. A group is CHAT + STUDY together: members chat
freely, and Ganitra sits quietly in the group — it speaks only
when (a) a member posts a maths question (detected by meaning,
via the real solve pipeline — no tag, no button needed),
(b) a peer's answer to a maths question is wrong (a polite
correction), or (c) a member addresses Ganitra by name — on
ANY topic: the name-called question is answered for real,
via Ganitra's bounded local-intelligence path when the native
maths pipeline has no answer. Unsupported questions remain
unanswered rather than being sent to a hosted provider. A follow-up
to Ganitra's own last answer — "samjhao", "phir se karo",
"details mai chahiye", or
any reply aimed at its answer post — counts as addressed to
Ganitra (Wave 225, Suraj's 23 Nov 2026 spec nuance; the
plain-message path completed in Wave 228). Ordinary
member-to-member chat is never policed.

IDENTITY (Suraj's security condition, 22 Nov): group membership
is keyed to a MOBILE NUMBER, WhatsApp-style. The base app login
does NOT change (name + class + board + 3 favourites +
password; the app stays fully usable without a phone). But
group features require a mobile number on the account:

- a user sets a 10-digit Indian mobile number (stored in this
  module's own table in the same SQLite file — accounts.py is
  untouched, the chats.py lazy-table pattern);
- the admin adds members BY MOBILE NUMBER — the number
  identifies the account;
- EVERY member must have a number, no exceptions: a person
  whose account has no number can never be resolved by a
  number, so they can never be added — at creation or later.
  An unresolvable number fails with a clear message (the
  person may not have added their number yet) and creation
  proceeds with the number-holding members only, still
  respecting the minimum-2 rule;
- NO SMS OTP at launch (Suraj's standing no-money rule): the
  number is a DECLARED identity, not an OTP-verified one.
  OTP verification is a documented future upgrade.

LIMITS: 2–30 members per group; only the group admin adds or
removes members; the creator is the admin. Any member can
report a message; the owner account (id 1) sees all groups,
members, recent activity and reports, and can close a group
or remove a member.

STORAGE LEAN (PythonAnywhere free disk): text only, post
bodies capped, only the latest MAX_POSTS_KEPT posts are kept
per group (older ones pruned on write).

SOLVE + LEARNING: a detected maths question is answered by
api._solve_friendly — the local maths pipeline. Name-called
school questions use bounded local_intelligence; unknown
questions are declined. Outcomes continue through the app's
existing learning pipeline; this module adds no second format.
"""

import re
import sqlite3
import time
from fractions import Fraction

import accounts

OWNER_ID = 1
MIN_MEMBERS = 2
MAX_MEMBERS = 30
MAX_POSTS_KEPT = 200
MAX_POST_CHARS = 1000
MAX_ANSWER_CHARS = 1600
MAX_NAME_CHARS = 60
# Ek hi group type (Suraj, 11 Dec 2026): Personal aur Ganitra
# group merge — chat bhi, maths sawal par Ganitra ka jawab bhi,
# naam lekar puche to kisi bhi topic par jawab bhi. Purane
# saare group isi ek type me aa jate hai (_connect migration).
GROUP_TYPE = 'ganitra'

_SCHEMA = """
CREATE TABLE IF NOT EXISTS user_phones (
    user_id    INTEGER PRIMARY KEY,
    phone      TEXT NOT NULL UNIQUE,
    updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS study_groups (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT NOT NULL,
    admin_id   INTEGER NOT NULL,
    created_at INTEGER NOT NULL,
    closed_at  INTEGER
);
CREATE TABLE IF NOT EXISTS group_members (
    group_id  INTEGER NOT NULL,
    user_id   INTEGER NOT NULL,
    added_by  INTEGER NOT NULL,
    joined_at INTEGER NOT NULL,
    PRIMARY KEY (group_id, user_id)
);
CREATE TABLE IF NOT EXISTS group_posts (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    group_id   INTEGER NOT NULL,
    author_id  INTEGER,
    kind       TEXT NOT NULL,
    body       TEXT NOT NULL,
    reply_to   INTEGER,
    created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_group_posts_group
    ON group_posts (group_id, id);
CREATE TABLE IF NOT EXISTS group_reactions (
    post_id    INTEGER NOT NULL,
    user_id    INTEGER NOT NULL,
    emoji      TEXT NOT NULL,
    created_at INTEGER NOT NULL,
    PRIMARY KEY (post_id, user_id, emoji)
);
CREATE TABLE IF NOT EXISTS group_reports (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    group_id    INTEGER NOT NULL,
    post_id     INTEGER NOT NULL,
    reporter_id INTEGER NOT NULL,
    reason      TEXT NOT NULL DEFAULT '',
    created_at  INTEGER NOT NULL
);
"""

# Post kinds: chat (ordinary talk), question (a maths question
# Ganitra answered), peer_answer (an answer to a question post),
# ganitra (Ganitra's auto-answer), ganitra_note (a correction or
# the maths-only line — Ganitra speaking without a full answer).


def _connect():
    conn = sqlite3.connect(accounts.db_path())
    conn.row_factory = sqlite3.Row
    conn.executescript(_SCHEMA)
    # Merge migration: purane Personal/Ganitra dono type ke
    # group ab ek hi type ke hai — jo bhi purana type pada ho,
    # use ek canonical type me badal do.
    try:
        conn.execute(
            "ALTER TABLE study_groups ADD COLUMN group_type "
            "TEXT DEFAULT 'ganitra'")
    except Exception:
        pass
    try:
        conn.execute(
            "ALTER TABLE study_groups ADD COLUMN ai_muted "
            "INTEGER NOT NULL DEFAULT 0")
    except Exception:
        pass
    try:
        cur = conn.execute(
            "UPDATE study_groups SET group_type = ? "
            "WHERE group_type IS NULL OR group_type != ?",
            (GROUP_TYPE, GROUP_TYPE))
        if cur.rowcount:
            conn.commit()
    except Exception:
        pass
    return conn


# ---------------------------------------------------------------------------
# Mobile numbers
# ---------------------------------------------------------------------------

def normalise_phone(raw):
    """A 10-digit Indian mobile from typed input, or None.

    Accepts spaces, a leading +91 / 91 / 0. Indian mobiles start
    6–9. Anything else is not a usable group identity."""
    if raw is None:
        return None
    digits = re.sub(r"\D", "", str(raw))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if re.fullmatch(r"[6-9]\d{9}", digits):
        return digits
    return None


def get_phone(user_id):
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT phone FROM user_phones WHERE user_id = ?",
            (user_id,)).fetchone()
        return row["phone"] if row else None
    finally:
        conn.close()


def set_phone(user_id, raw):
    """Set/replace the account's mobile number.

    Returns (phone, None) on success, (None, error) otherwise.
    One number belongs to one account — a number already held
    by another account is refused."""
    phone = normalise_phone(raw)
    if phone is None:
        return None, ("This is not a valid mobile number — "
                      "enter a 10-digit Indian mobile number.")
    conn = _connect()
    try:
        holder = conn.execute(
            "SELECT user_id FROM user_phones WHERE phone = ?",
            (phone,)).fetchone()
        if holder and holder["user_id"] != user_id:
            return None, ("This number is already used by another "
                          "Ganitra account. One number, one account.")
        conn.execute(
            "INSERT INTO user_phones (user_id, phone, updated_at) "
            "VALUES (?, ?, ?) ON CONFLICT(user_id) DO UPDATE SET "
            "phone = excluded.phone, updated_at = excluded.updated_at",
            (user_id, phone, int(time.time())))
        conn.commit()
        try:
            rows = conn.execute(
                "SELECT group_id, added_by FROM group_pending_phones "
                "WHERE phone = ?", (phone,)).fetchall()
            for r in rows:
                if _is_closed(conn, r["group_id"]):
                    continue
                already = conn.execute(
                    "SELECT 1 FROM group_members WHERE group_id = ? "
                    "AND user_id = ?",
                    (r["group_id"], user_id)).fetchone()
                count = conn.execute(
                    "SELECT COUNT(*) FROM group_members "
                    "WHERE group_id = ?", (r["group_id"],)).fetchone()[0]
                if already or count < MAX_MEMBERS:
                    conn.execute(
                        "INSERT OR IGNORE INTO group_members "
                        "(group_id, user_id, added_by, joined_at) "
                        "VALUES (?, ?, ?, ?)",
                        (r["group_id"], user_id, r["added_by"],
                         int(time.time())))
                    conn.execute(
                        "DELETE FROM group_pending_phones "
                        "WHERE phone = ? AND group_id = ?",
                        (phone, r["group_id"]))
            conn.commit()
        except Exception:
            pass
        return phone, None
    finally:
        conn.close()


def user_by_phone(phone):
    """The account row holding this (normalised) number, or
    None. A number-less account can never be found here — that
    is exactly Suraj's every-member-has-a-number rule."""
    conn = _connect()
    try:
        return conn.execute(
            "SELECT u.* FROM user_phones p JOIN users u "
            "ON u.id = p.user_id WHERE p.phone = ?",
            (phone,)).fetchone()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Groups and members
# ---------------------------------------------------------------------------

def _group_id_value(group_id):
    """Accept either a group id or the group record returned by create_group."""
    if isinstance(group_id, dict):
        group_id = group_id.get("id")
    elif isinstance(group_id, (tuple, list)) and group_id:
        group_id = group_id[0]
    if isinstance(group_id, str) and group_id.isdigit():
        return int(group_id)
    return group_id


def _group_row(conn, group_id):
    group_id = _group_id_value(group_id)
    return conn.execute(
        "SELECT * FROM study_groups WHERE id = ?",
        (group_id,)).fetchone()


def _member_ids(conn, group_id):
    group_id = _group_id_value(group_id)
    return [r["user_id"] for r in conn.execute(
        "SELECT user_id FROM group_members WHERE group_id = ? "
        "ORDER BY joined_at, user_id", (group_id,))]


def _resolve_numbers(phone_texts):
    """Resolve typed numbers to accounts.

    Returns (users, failures): users are account rows in input
    order (deduped); failures is a list of (typed, message) for
    every number that could not be added — not a valid number,
    or no account holds it (unregistered, OR the student has
    not added a mobile number to their account yet — from
    outside those two look the same, so the message says both
    plainly)."""
    users, failures, seen = [], [], set()
    for raw in phone_texts:
        phone = normalise_phone(raw)
        if phone is None:
            failures.append((raw, "ye sahi 10-digit mobile number "
                                  "nahi hai"))
            continue
        if phone in seen:
            continue
        seen.add(phone)
        row = user_by_phone(phone)
        if row is None:
            failures.append(
                (raw, "is number par koi Ganitra account nahi mila "
                      "— ya to ye number register nahi hai, ya us "
                      "student ne abhi apne account me mobile "
                      "number add hi nahi kiya hai. Pehle use apna "
                      "number add karne ko kaho."))
            continue
        users.append(row)
    return users, failures


def _pending_count(conn, group_id):
    """Reserved seats: invited numbers not yet on Ganitra."""
    try:
        return conn.execute(
            "SELECT COUNT(*) FROM group_pending_phones "
            "WHERE group_id = ?", (group_id,)).fetchone()[0]
    except Exception:
        return 0


def create_group(creator_id, name, member_phone_texts, group_type=None):
    """Create a group. Returns (group, failures, error).

    The creator is admin and counts as a member. EVERY member
    must have a mobile number: intended members are named by
    number, so a number-less person simply cannot be resolved
    and lands in `failures` with a clear message; the group is
    created with the resolvable members only, and only when
    the total still respects the 2–30 rule."""
    name = (name or "").strip()[:MAX_NAME_CHARS]
    if not name:
        return None, [], "Group ka naam likho."
    if get_phone(creator_id) is None:
        return None, [], ("Group banane ke liye pehle apna mobile "
                          "number add karo (upar wale box me).")
    users, failures = _resolve_numbers(member_phone_texts)
    others = [u for u in users if u["id"] != creator_id]
    # Wave 254: dost Ganitra par nahi hai to bhi group bane —
    # number pending rahega, dost number add karte hi join.
    pending = []
    for raw, _msg in failures:
        p = normalise_phone(raw)
        if p and p != get_phone(creator_id) and p not in pending:
            pending.append(p)
    failures = [(r, m) for r, m in failures
                if normalise_phone(r) is None]
    total = 1 + len(others) + len(pending)
    if total < MIN_MEMBERS:
        return None, failures, (
            "Group ke liye kam se kam 2 log chahiye — ek aur "
            "member ka sahi mobile number add karo.")
    if total > MAX_MEMBERS:
        return None, failures, (
            f"Ek group me zyada se zyada {MAX_MEMBERS} log ho "
            "sakte hain.")
    conn = _connect()
    try:
        now = int(time.time())
        # group_type argument purani calls ke liye rakha hai,
        # lekin ab type ek hi hai — jo bhi aaye, ignore.
        cur = conn.execute(
            "INSERT INTO study_groups (name, admin_id, created_at, group_type) "
            "VALUES (?, ?, ?, ?)",
            (name, creator_id, now, GROUP_TYPE))
        gid = cur.lastrowid
        conn.execute(
            "INSERT INTO group_members (group_id, user_id, "
            "added_by, joined_at) VALUES (?, ?, ?, ?)",
            (gid, creator_id, creator_id, now))
        for u in others:
            conn.execute(
                "INSERT INTO group_members (group_id, user_id, "
                "added_by, joined_at) VALUES (?, ?, ?, ?)",
                (gid, u["id"], creator_id, now))
        conn.execute(
            "CREATE TABLE IF NOT EXISTS group_pending_phones "
            "(group_id INTEGER, phone TEXT, added_by INTEGER)")
        for p in pending:
            conn.execute(
                "INSERT INTO group_pending_phones VALUES (?, ?, ?)",
                (gid, p, creator_id))
        conn.commit()
        group = _group_row(conn, gid)
        return dict(group), failures, None
    finally:
        conn.close()


def add_member(group_id, actor_id, phone_raw):
    """Admin-only add by mobile number. (ok, error)."""
    group_id = _group_id_value(group_id)
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        if group["closed_at"]:
            return False, "Ye group band ho chuka hai."
        if group["admin_id"] != actor_id:
            return False, "Sirf group admin hi member add kar sakta hai."
        users, failures = _resolve_numbers([phone_raw])
        if failures:
            return False, f"{phone_raw}: {failures[0][1]}"
        user = users[0]
        ids = _member_ids(conn, group_id)
        if user["id"] in ids:
            return False, "Ye member pehle se group me hai."
        if len(ids) + _pending_count(conn, group_id) >= MAX_MEMBERS:
            return False, (f"Group full hai — zyada se zyada "
                           f"{MAX_MEMBERS} members.")
        conn.execute(
            "INSERT INTO group_members (group_id, user_id, "
            "added_by, joined_at) VALUES (?, ?, ?, ?)",
            (group_id, user["id"], actor_id, int(time.time())))
        conn.commit()
        return True, None
    finally:
        conn.close()


def remove_member(group_id, actor_id, user_id, owner=False):
    """Remove a member. Admin-only (or the owner from the
    dashboard). The admin themselves cannot be removed — a
    group must keep its admin; close the group instead."""
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        if not owner and group["admin_id"] != actor_id:
            return False, ("Sirf group admin hi member hata "
                           "sakta hai.")
        if user_id == group["admin_id"]:
            return False, ("Group admin ko nahi hataya ja sakta — "
                           "group band karna hai to close karo.")
        cur = conn.execute(
            "DELETE FROM group_members WHERE group_id = ? AND "
            "user_id = ?", (group_id, user_id))
        conn.commit()
        if cur.rowcount == 0:
            return False, "Ye member group me hai hi nahi."
        return True, None
    finally:
        conn.close()


def leave_group(group_id, user_id):
    """Wave 218: a member leaves on their own (Suraj's spec,
    22 Nov 2026 — har member ko leave ka option). If the
    admin leaves, admin passes to the earliest-joined
    remaining member; if nobody remains, the group closes."""
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        cur = conn.execute(
            "DELETE FROM group_members WHERE group_id = ? AND "
            "user_id = ?", (group_id, user_id))
        if cur.rowcount == 0:
            conn.commit()
            return False, "Tum is group me ho hi nahi."
        if group["admin_id"] == user_id:
            nxt = conn.execute(
                "SELECT user_id FROM group_members WHERE "
                "group_id = ? ORDER BY joined_at, user_id "
                "LIMIT 1", (group_id,)).fetchone()
            if nxt is None:
                conn.execute(
                    "UPDATE study_groups SET closed_at = ? "
                    "WHERE id = ?", (int(time.time()), group_id))
            else:
                conn.execute(
                    "UPDATE study_groups SET admin_id = ? "
                    "WHERE id = ?", (nxt[0], group_id))
        conn.commit()
        return True, None
    finally:
        conn.close()


def close_group(group_id, actor_id, owner=False):
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        if not owner and group["admin_id"] != actor_id:
            return False, "Sirf group admin hi group band kar sakta hai."
        if group["closed_at"]:
            return False, "Ye group pehle se band hai."
        conn.execute(
            "UPDATE study_groups SET closed_at = ? WHERE id = ?",
            (int(time.time()), group_id))
        conn.commit()
        return True, None
    finally:
        conn.close()


def is_member(group_id, user_id):
    group_id = _group_id_value(group_id)
    conn = _connect()
    try:
        return conn.execute(
            "SELECT 1 FROM group_members WHERE group_id = ? AND "
            "user_id = ?", (group_id, user_id)).fetchone() is not None
    finally:
        conn.close()


def get_group(group_id):
    conn = _connect()
    try:
        row = _group_row(conn, group_id)
        return dict(row) if row else None
    finally:
        conn.close()


def list_members(group_id):
    group_id = _group_id_value(group_id)
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT u.id, COALESCE(NULLIF(u.display_name, ''), u.name) AS name, u.class_text, p.phone "
            "FROM group_members m JOIN users u ON u.id = m.user_id "
            "LEFT JOIN user_phones p ON p.user_id = u.id "
            "WHERE m.group_id = ? ORDER BY m.joined_at, u.id",
            (group_id,)).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def list_groups_for(user_id):
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT g.*, (SELECT COUNT(*) FROM group_members m "
            "WHERE m.group_id = g.id) AS member_count "
            "FROM study_groups g JOIN group_members mine "
            "ON mine.group_id = g.id AND mine.user_id = ? "
            "ORDER BY g.created_at DESC", (user_id,)).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Posts: chat, questions, peer answers, Ganitra's voice
# ---------------------------------------------------------------------------

def list_posts(group_id, limit=MAX_POSTS_KEPT):
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT p.*, u.name AS author_name, "
            "rp.body AS reply_preview_body, "
            "COALESCE(ru.name, 'Ganitra') AS reply_preview_author "
            "FROM group_posts p "
            "LEFT JOIN users u ON u.id = p.author_id "
            "LEFT JOIN group_posts rp ON rp.id = p.reply_to "
            "AND rp.group_id = p.group_id "
            "LEFT JOIN users ru ON ru.id = rp.author_id "
            "WHERE p.group_id = ? ORDER BY p.id DESC LIMIT ?",
            (group_id, limit)).fetchall()
        posts = [dict(r) for r in reversed(rows)]
        # Wave 238: emoji reactions summary per post.
        try:
            for p in posts:
                p["reactions"] = [dict(r) for r in conn.execute(
                    "SELECT emoji, COUNT(*) AS n FROM "
                    "group_reactions WHERE post_id = ? "
                    "GROUP BY emoji", (p["id"],)).fetchall()]
        except Exception:
            for p in posts:
                p["reactions"] = []
        return posts
    finally:
        conn.close()


def _insert_post(conn, group_id, author_id, kind, body, reply_to=None):
    # Wave 233: the storage cap cuts on a word boundary (see
    # _truncate_words) — the old hard slice cut words in half.
    body = _truncate_words(body or "", MAX_ANSWER_CHARS)
    cur = conn.execute(
        "INSERT INTO group_posts (group_id, author_id, kind, "
        "body, reply_to, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (group_id, author_id, kind, body, reply_to, int(time.time())))
    # Lean storage: keep only the latest MAX_POSTS_KEPT posts.
    conn.execute(
        "DELETE FROM group_posts WHERE group_id = ? AND id NOT IN "
        "(SELECT id FROM group_posts WHERE group_id = ? "
        "ORDER BY id DESC LIMIT ?)",
        (group_id, group_id, MAX_POSTS_KEPT))
    return cur.lastrowid


def _strip_markup(text):
    return re.sub(r"<[^>]+>", "", str(text or "")).strip()


# Wave 233: one step line's display budget in a group answer.
_STEP_CHARS = 240


def _truncate_words(text, limit):
    """`text` cut to at most `limit` characters on a WORD
    boundary, with an ellipsis marking the cut — never
    mid-word. (The pre-233 group code hard-sliced steps at
    240 chars and whole bodies at MAX_ANSWER_CHARS, which is
    exactly how group replies arrived cut in half of a word.)
    A single token longer than the limit (a long formula) is
    hard-cut — there is no boundary to honour — and still
    carries the ellipsis."""
    text = str(text or "")
    if len(text) <= limit:
        return text
    if limit < 2:
        return text[:limit]
    cut = text[:limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:")
    if not cut:
        cut = text[:limit - 1]
    return cut + "…"


def _answer_body(result, max_steps=6):
    """Ganitra's group answer as plain text: short steps, then
    the answer exactly once (the standing format lock).

    Wave 233: the assembly is budget-aware and word-safe. The
    "Answer: …" line is reserved FIRST and is never cut;
    steps are added while they fit the remaining budget, each
    word-truncated to _STEP_CHARS (and to the budget itself
    when nearly out of room) instead of being hard-sliced.

    Wave 235: exactly ONE "Answer:" line, always. AI prose
    answers could carry the label twice — the answer field
    itself starting "Answer: …", and/or a step restating the
    final line in answer-phrasing with different formatting
    ("Answer: x = 2" above a tail "Answer: 2"), which the
    shaping layer's exact-match dedupe cannot see. The tail
    below is the one reserved line, so the label is stripped
    off the answer and any answer-labelled step is dropped."""
    answer = _strip_markup(result.get("answer"))
    answer = re.sub(
        r"^(?:the\s+)?(?:final\s+)?(?:answer|ans|jawab|"
        r"उत्तर|अंतिम\s+उत्तर)\s*[:\-]\s*",
        "", answer, flags=re.IGNORECASE).strip()
    tail = f"Answer: {answer}" if answer else ""
    budget = MAX_ANSWER_CHARS - (len(tail) + 1 if tail else 0)
    lines = []
    for step in (result.get("steps") or [])[:max_steps]:
        step = _strip_markup(step)
        if not step:
            continue
        if re.match(r"(?:the\s+)?(?:final\s+)?(?:answer|ans|"
                    r"jawab|उत्तर|अंतिम\s+उत्तर)\s*[:\-]",
                    step, flags=re.IGNORECASE):
            continue
        if answer and step == answer:
            continue
        step = _truncate_words(step, _STEP_CHARS)
        if len(step) > budget:
            if budget < 40:
                break
            step = _truncate_words(step, budget)
        lines.append(step)
        budget -= len(step) + 1
        if budget <= 0:
            break
    if tail:
        lines.append(tail)
    return "\n".join(lines)


def _classify(result):
    """What the solve pipeline's outcome means in a group:
    'answer' (a real answer, native or AI-leg), 'wrong_question'
    (a maths attempt with a defect — the plain call-out),
    'plain' (a one-line standing reply: nonmaths / greeting /
    science / not-found), or 'none'."""
    if not isinstance(result, dict):
        return "none"
    kind = result.get("fallback_kind")
    op = result.get("op")
    if kind == "wrong_question" or op == "wrong_question":
        return "wrong_question"
    if result.get("plain") or kind in ("nonmaths", "greeting",
                                       "not_found", "science") \
            or op in ("nonmaths", "science"):
        return "plain"
    answer = result.get("answer")
    if isinstance(answer, str) and answer.strip():
        return "answer"
    return "none"


def _solve(text):
    from api import _solve_friendly
    return _solve_friendly(text)


_NAME_RE = re.compile(r"\bganitra\b", re.I)


def _strip_name(text):
    """The question with Ganitra's name taken out — what the
    student is actually asking, once the call is removed."""
    q = _NAME_RE.sub(" ", str(text or ""))
    return re.sub(r"\s+", " ", q).strip(" ,:;—-").strip()


def _named_answer(text):
    """Answer a name-called group question using local knowledge only.

    A group name-call must never enter a hosted-provider fallback.
    Supported local questions receive a bounded answer; unsupported
    questions return None so the caller can use its honest no-answer
    response.
    """
    q = _strip_name(text)
    if not q:
        return None
    try:
        from local_intelligence import answer_local
        result = answer_local(q, include_general=True)
    except Exception:
        return None
    if isinstance(result, dict) and _classify(result) == "answer":
        return result
    return None

_CONTEXTUAL_REPLY_RE = re.compile(
    r"\b(?:why|how|what|which|explain|meaning|means|"
    r"correct|true|right|wrong|agree|disagree|"
    r"kyu|kyun|kaise|kya|iska|iski|iske|matlab|"
    r"samjhao|samjha[o]?|sahi|galat|batao|reason)\b|"
    r"क्या|क्यों|कैसे|मतलब|समझाओ|सही|गलत|कारण",
    re.I)


def _contextual_reply_prompt(target, reply_text):
    """Pair a member's reply with the exact post they replied to.
    Bound both excerpts so a long group post cannot inflate the prompt."""
    quoted = _truncate_words(_strip_markup(
        (target or {}).get("body", "")), 500)
    author = _truncate_words(_strip_markup(
        (target or {}).get("author_name", "group member")), 60)
    reply = _truncate_words(reply_text, 500)
    return (
        "You are replying inside a student group conversation. "
        "Understand the quoted post and the member's reply together. "
        "Answer the follow-up in context, not as an unrelated new ask. "
        "If the intended reference is still unclear, ask one short "
        "clarification. Be kind, concise, and use the member's language.\n\n"
        f"Message by {author}: {quoted}\n"
        f"Member's reply: {reply}"
    )


def _contextual_reply_requested(text):
    """Only clear question/explanation language triggers a contextual
    answer. A bare reaction with a trailing question mark ("Nice?")
    is not enough; one-word follow-ups like "Why?" remain valid."""
    value = str(text or "").strip()
    if not value:
        return False
    if _CONTEXTUAL_REPLY_RE.search(value):
        return True
    words = re.findall(r"\w+", value, flags=re.UNICODE)
    return len(words) >= 2 and ("?" in value or "？" in value)


def _named_body(result):
    """The named answer's post body: the full steps+answer
    format when the legs gave real working, the bare answer
    when they gave prose (whose single step merely restates
    the answer — the steps+answer format would print it
    twice)."""
    ans = _strip_markup(result.get("answer"))
    steps = [_strip_markup(s) for s in (result.get("steps")
                                        or [])]
    if not any(s and s != ans for s in steps):
        return _truncate_words(ans, MAX_ANSWER_CHARS)
    return _answer_body(result)


def _named_honest_line(text):
    """Wave 228 (Deploy-71 fix): what a name-called question
    earns when the AI legs genuinely have nothing right now
    (quota gone, providers down) — a kind honest line in
    Ganitra's voice: the answer could not be fetched just
    now, ask again in a little while. It replaces ONLY the
    not-found clarification line for a name-called question:
    that line tells the student their question was unclear
    ("maths ka sawal thoda saaf likh kar bhejo"), which is
    false and unfair when the question was clear and was
    addressed to Ganitra by name. The maths-only guard line
    (the nonmaths outcome) is a different standing reply and
    is untouched."""
    try:
        from fallback import _looks_hindi
        hindi = _looks_hindi(text)
    except Exception:
        hindi = False
    if hindi:
        return ("Is sawal ka jawab main abhi la nahi paya — "
                "thodi der me phir se puchna, main pakka "
                "dobara koshish karunga. Tab tak koi maths ka "
                "sawal ho to bhejo, main turant hal kar "
                "dunga. 🙂")
    return ("I could not fetch the answer to this one just "
            "now — please ask again in a little while and I "
            "will try my best again. Till then, if you have "
            "a maths question, send it and I will solve it "
            "right away. 🙂")


_NUMBER_RE = re.compile(r"-?\d+\s*/\s*\d+|-?\d+\.\d+|-?\d+")


def _values(text):
    """Numeric values in a text, as Fractions where possible."""
    out = []
    for tok in _NUMBER_RE.findall(str(text or "")):
        tok = tok.replace(" ", "")
        try:
            out.append(Fraction(tok))
        except (ValueError, ZeroDivisionError):
            continue
    return out


def _reference_answer(group_id, question_post):
    """Ganitra's known answer for a question post: its stored
    auto-answer when there is one, else a fresh solve. Returns
    the answer TEXT (short form) or None when Ganitra itself
    has no answer to judge against."""
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT body FROM group_posts WHERE group_id = ? AND "
            "reply_to = ? AND kind = 'ganitra' ORDER BY id LIMIT 1",
            (group_id, question_post["id"])).fetchone()
    finally:
        conn.close()
    if row:
        m = re.search(r"^Answer:\s*(.+)$", row["body"], re.M)
        if m:
            return m.group(1).strip()
    result = _solve(question_post["body"])
    if _classify(result) == "answer":
        return _strip_markup(result.get("answer"))
    return None


def _correction_body(question_text, reference_answer):
    try:
        from fallback import _looks_hindi
        hindi = _looks_hindi(question_text)
    except Exception:
        hindi = False
    if hindi:
        return ("Ek chhota sa correction — is sawal ka sahi jawab "
                f"{reference_answer} hai. Koi baat nahi, try karna "
                "hi seekhna hai, lage raho!")
    return ("A small correction — the correct answer to this "
            f"question is {reference_answer}. Good try, keep "
            "going!")


_MATHS_HINT_RE = re.compile(
    r"\d|[+\-*/=^]|\b(solve|equation|algebra|geometry|"
    r"trigonometry|calculus|fraction|percentage|percent|"
    r"hcf|lcm|sqrt|square|cube|circle|triangle|angle|"
    r"samikaran|ganit|maths?|jod|ghata|guna|bhag|"
    r"pratishat|kshetrafal|paridhi|ages?|years? old|times as|"
    r"twice|thrice|umar|kitna|kitne|kitni|ratio|average|"
    r"ausat|speed|distance|doori|byaaj|interest|profit|"
    r"loss|laabh|haani|sum of|difference|product of)\b", re.I)


def _looks_maths(text):
    return bool(_MATHS_HINT_RE.search(text or ""))


def post_message(group_id, author_id, text, reply_to=None):
    """Post one member message and let Ganitra react.

    Returns (post, ganitra_posts, error): the member's stored
    post, the list of Ganitra posts it triggered (usually
    empty — Ganitra stays silent in ordinary chat), and an
    error string when the post was refused."""
    text = (text or "").strip()
    if not text:
        return None, [], "Kuch likho pehle."
    text = text[:MAX_POST_CHARS]
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return None, [], "Group nahi mila."
        if group["closed_at"]:
            return None, [], "Ye group band ho chuka hai."
        if not conn.execute(
                "SELECT 1 FROM group_members WHERE group_id = ? "
                "AND user_id = ?", (group_id, author_id)).fetchone():
            return None, [], "Tum is group ke member nahi ho."
        target = None
        if reply_to:
            target = conn.execute(
                "SELECT p.*, u.name AS author_name FROM group_posts p "
                "LEFT JOIN users u ON u.id = p.author_id "
                "WHERE p.id = ? AND p.group_id = ?",
                (reply_to, group_id)).fetchone()
            if target is not None:
                target = dict(target)
        # A reply to a question is normally a peer answer, but an explicit
        # Ganitra mention changes the recipient: do not swallow it in the
        # peer-answer judging path. The AI reply will remain threaded to this
        # exact member post, while ordinary peer answers keep their old flow.
        _contextual_target = bool(
            target is not None
            and target.get("author_id") is not None
            and target.get("kind") in ("chat", "question")
            and _contextual_reply_requested(text))
        kind = ("peer_answer" if (target and target["kind"] == "question"
                                  and not _NAME_RE.search(text)
                                  and not _contextual_target)
                else "chat")
        ai_muted = bool(group["ai_muted"]) if "ai_muted" in group.keys() else False
        post_id = _insert_post(conn, group_id, author_id, kind,
                               text, reply_to if target else None)
        conn.commit()
        post = dict(conn.execute(
            "SELECT * FROM group_posts WHERE id = ?",
            (post_id,)).fetchone())
    finally:
        conn.close()

    ganitra_posts = []
    if ai_muted:
        # Phase 1 AI-mute: admin ne Ganitra ko chup rakha hai —
        # member message save hota hai, Ganitra bilkul nahi bolta.
        return post, ganitra_posts, None
    if kind == "peer_answer":
        note = _check_peer_answer(group_id, target, text)
        if note:
            ganitra_posts.append(note)
        return post, ganitra_posts, None

    # Context-aware prediction: when a member explicitly replies to
    # another member's ordinary message with a question/explanation ask,
    # give the AI the exact quoted post plus the reply. No trigger for
    # ordinary chat, reactions, or replies without a clear question cue.
    if (target is not None
            and target.get("author_id") is not None
            and target.get("kind") in ("chat", "question")
            and _contextual_reply_requested(text)):
        contextual = _named_answer(
            _contextual_reply_prompt(target, text))
        if contextual is not None:
            conn = _connect()
            try:
                pid = _insert_post(
                    conn, group_id, None, "ganitra",
                    _named_body(contextual), reply_to=post["id"])
                conn.commit()
                ganitra_posts.append(dict(conn.execute(
                    "SELECT * FROM group_posts WHERE id = ?",
                    (pid,)).fetchone()))
            finally:
                conn.close()
            return post, ganitra_posts, None

    # Wave 225 (Suraj's 23 Nov 2026 spec nuance): a follow-up
    # to Ganitra's OWN last answer counts as addressed to
    # Ganitra — "samjhao" / "galat hai, phir se karo" right
    # after its answer, or any reply aimed at its answer post,
    # must not earn silence. Redo/explain re-solve the original
    # question here; any other follow-up falls through to the
    # normal pipeline with addressed=True.
    follow = _own_answer_followup(group_id, post, target, text)
    if follow is not None and follow[0] in (
            "redo", "explain", "detail", "steps"):
        note = _answer_followup(group_id, post, follow[1],
                                follow[0], anchor_post=follow[2])
        if note:
            ganitra_posts.append(note)
            return post, ganitra_posts, None

    # A fresh message: Ganitra detects maths questions by
    # meaning through the real pipeline. Ordinary chat earns
    # silence — the pipeline's plain / not-found outcomes for
    # unaddressed chat are simply not posted.
    # Ek hi merged group (Suraj, 11 Dec 2026): Personal aur
    # Ganitra type merge — maths sawal par Ganitra khud jawab
    # dega, naam lekar puche to kisi bhi topic par, aur normal
    # chat par chup rahega (plain outcome neeche post nahi hota).
    result = _solve(text)
    outcome = _classify(result)
    addressed = bool(re.search(r"\bganitra\b", text, re.I)) \
        or follow is not None
    # Wave 228: a member who calls Ganitra by name gets an
    # answer on any topic (23 Nov spec) — when the native
    # pipeline has none (the maths-only guard, or a total
    # miss), the question goes to the verified AI legs
    # before any guard line is posted. Greetings and the
    # science guidance keep their designed one-liners; a
    # maths question keeps its native answer exactly as
    # now. When the legs also have nothing, the standing
    # plain outcome below stands — never a fake answer
    # (Deploy-71 fix: a standing NOT-FOUND outcome becomes
    # the kind honest line — see _named_honest_line).
    named = None
    if _NAME_RE.search(text) and outcome in ("plain", "none") \
            and not (isinstance(result, dict) and
                     result.get("fallback_kind") in
                     ("greeting", "science")):
        named = _named_answer(text)
    conn = _connect()
    try:
        if named is not None:
            pid = _insert_post(conn, group_id, None, "ganitra",
                               _named_body(named),
                               reply_to=post["id"])
            ganitra_posts.append(dict(conn.execute(
                "SELECT * FROM group_posts WHERE id = ?",
                (pid,)).fetchone()))
        elif named is None and _NAME_RE.search(text) and (
                outcome == "none" or
                (outcome == "plain" and isinstance(result, dict)
                 and result.get("fallback_kind")
                 == "not_found")):
            # Wave 228 (Deploy-71 fix): the question was
            # addressed to Ganitra by name, the legs were
            # tried and genuinely have nothing right now, and
            # the standing outcome would be the not-found
            # clarification line (or, for a "none" outcome,
            # silence) — neither is an honest reply to a
            # clear name-called question. Post the kind
            # honest line instead. The maths-only guard line
            # (a plain outcome of kind "nonmaths") still
            # stands exactly as pinned.
            pid = _insert_post(conn, group_id, None,
                               "ganitra_note",
                               _named_honest_line(text),
                               reply_to=post["id"])
            ganitra_posts.append(dict(conn.execute(
                "SELECT * FROM group_posts WHERE id = ?",
                (pid,)).fetchone()))
        elif outcome == "answer" and (
                addressed or _looks_maths(text)):
            # Maths sawal = question post. Naam lekar GK/general
            # puche to jawab milega, lekin post chat hi rahega.
            # Bina naam general/GK par Ganitra chup rahega —
            # native AI leg jawab de bhi de to post nahi hoga.
            if _looks_maths(text):
                conn.execute(
                    "UPDATE group_posts SET kind = 'question' "
                    "WHERE id = ?", (post["id"],))
            pid = _insert_post(conn, group_id, None, "ganitra",
                               _answer_body(result),
                               reply_to=post["id"])
            ganitra_posts.append(dict(conn.execute(
                "SELECT * FROM group_posts WHERE id = ?",
                (pid,)).fetchone()))
        elif outcome == "wrong_question":
            pid = _insert_post(
                conn, group_id, None, "ganitra_note",
                _strip_markup(result.get("answer")),
                reply_to=post["id"])
            ganitra_posts.append(dict(conn.execute(
                "SELECT * FROM group_posts WHERE id = ?",
                (pid,)).fetchone()))
        elif outcome == "plain" and addressed:
            # Asked to Ganitra by name and not maths (or a
            # greeting): the standing one-line reply.
            line = _strip_markup(result.get("answer"))
            if line:
                pid = _insert_post(conn, group_id, None,
                                   "ganitra_note", line,
                                   reply_to=post["id"])
                ganitra_posts.append(dict(conn.execute(
                    "SELECT * FROM group_posts WHERE id = ?",
                    (pid,)).fetchone()))
        conn.commit()
    finally:
        conn.close()
    conn = _connect()
    try:
        post = dict(conn.execute(
            "SELECT * FROM group_posts WHERE id = ?",
            (post["id"],)).fetchone())
    finally:
        conn.close()
    return post, ganitra_posts, None


def _followup_intent(text):
    """The follow-up classification for a group message, with
    Ganitra's name stripped first — a name mention must not
    stop "Ganitra, samjhao" from parsing. Wave 228: besides
    human_brain's redo/explain, the bare VIEW requests the
    1:1 chat has owned since Wave 148/226 — "details mai
    chahiye", "step by step batao" (followups'
    parse_bare_view_request) — count too; before this wave
    they parsed as nothing here and a plain group message
    asking for detail earned silence."""
    stripped = re.sub(r"\bganitra\b", " ", text or "", flags=re.I)
    try:
        from human_brain import parse_human_followup
        intent = parse_human_followup(stripped)
    except Exception:
        intent = None
    if intent is not None:
        return intent
    try:
        from followups import parse_bare_view_request
        return parse_bare_view_request(stripped)
    except Exception:
        return None


def _thread_question(group_id, anchor):
    """The original question post a Ganitra post belongs to,
    walking the reply chain (Wave 228 — the group thread
    anchor). One hop used to be all there was: a follow-up
    answer post points at the MEMBER's follow-up message,
    not at the question, so a second follow-up in a row
    ("samjhao" answered, then "phir se karo") lost the
    question and collapsed. The walk follows reply_to
    through Ganitra's own posts, and through a member post
    only when that post is itself a bare follow-up (the
    chain continues via the Ganitra answer that preceded
    it) — a fresh member message ends the walk, so an old
    unrelated answer is never claimed. Bounded and
    cycle-safe; None when the thread holds no question."""
    conn = _connect()
    try:
        cur = anchor
        seen = set()
        for _ in range(10):
            if cur is None or cur.get("id") in seen:
                return None
            seen.add(cur.get("id"))
            target_id = cur.get("reply_to")
            if not target_id:
                return None
            row = conn.execute(
                "SELECT * FROM group_posts WHERE id = ? AND "
                "group_id = ?", (target_id, group_id)).fetchone()
            if row is None:
                return None
            target = dict(row)
            if target["kind"] == "question":
                return target
            if target["kind"] in ("ganitra", "ganitra_note"):
                cur = target
                continue
            # A member post: the chain continues only when
            # it was itself a follow-up Ganitra answered —
            # via the latest Ganitra post before it.
            if _followup_intent(target["body"]) is None:
                return None
            row = conn.execute(
                "SELECT * FROM group_posts WHERE group_id = ? "
                "AND id < ? AND kind = 'ganitra' ORDER BY id "
                "DESC LIMIT 1", (group_id, target["id"])
                ).fetchone()
            if row is None:
                return None
            cur = dict(row)
        return None
    finally:
        conn.close()


def _own_answer_followup(group_id, post, target, text):
    """(intent, question_post, anchor_post) when this message
    follows up Ganitra's own last answer, else None
    (Wave 225, completed by Wave 228).

    Two shapes count: an explicit reply to Ganitra's answer
    post (or to its correction note), and a bare follow-up
    ask (redo / explain / detail / steps) posted right after
    Ganitra's answer — i.e. Ganitra's answer is the latest
    post in the group. The question is resolved through the
    thread anchor (_thread_question); when the thread holds
    no question post (Ganitra's answer was to a name-called
    general question), the anchor itself is returned so the
    caller can still re-serve from it. Anything else is
    ordinary chat and earns the usual silence."""
    intent = _followup_intent(text)
    anchor = None
    explicit = False
    if target is not None and target["kind"] in ("ganitra",
                                                 "ganitra_note"):
        anchor, explicit = target, True
    elif intent in ("redo", "explain", "detail", "steps"):
        conn = _connect()
        try:
            row = conn.execute(
                "SELECT * FROM group_posts WHERE group_id = ? "
                "AND id < ? ORDER BY id DESC LIMIT 1",
                (group_id, post["id"])).fetchone()
        finally:
            conn.close()
        if row is not None and row["kind"] == "ganitra":
            anchor = dict(row)
    if anchor is None:
        return None
    if not explicit and intent not in (
            "redo", "explain", "detail", "steps"):
        return None
    question = _thread_question(group_id, anchor)
    if intent in ("redo", "explain", "detail", "steps") \
            and question is None and anchor["kind"] != "ganitra":
        # A redo/explain aimed at a mere note (whose thread
        # holds no question and which carries no answer of
        # its own to re-serve) is not a follow-up we can
        # honour — ordinary addressed chat, as before.
        return None
    return (intent or "chat"), question, anchor


def _answer_followup(group_id, member_post, question_post,
                     intent, anchor_post=None):
    """Re-serve Ganitra's answer to the question a follow-up
    points at (Wave 225, completed by Wave 228): 'redo'
    solves it fresh, 'explain' / 'detail' / 'steps' solve
    it with fuller steps, each redo/explain behind its kind
    opening line.

    Wave 228: when the fresh solve cannot reproduce an
    answer this time (a leg's quota is gone, a cached miss
    intervenes — the Deploy-68 live shape, where the
    follow-up collapsed to silence or the generic line),
    Ganitra re-serves the answer it ALREADY gave in this
    thread — the anchor post's stored body — instead of
    going quiet: the answer of record is in the thread."""
    qtext = None
    if question_post is not None:
        qtext = question_post["body"]
    elif anchor_post is not None and anchor_post.get("reply_to"):
        conn = _connect()
        try:
            row = conn.execute(
                "SELECT body FROM group_posts WHERE id = ? "
                "AND group_id = ?",
                (anchor_post["reply_to"], group_id)).fetchone()
        finally:
            conn.close()
        if row is not None:
            qtext = row["body"]
    body = None
    if qtext:
        result = _solve(qtext)
        if _classify(result) == "answer":
            try:
                from fallback import _looks_hindi
                lang = "hi" if _looks_hindi(qtext) else "en"
            except Exception:
                lang = "en"
            body = _answer_body(
                result, max_steps=12 if intent in (
                    "explain", "detail", "steps") else 6)
            try:
                from human_brain import intro_line
                intro = intro_line(intent, lang)
            except Exception:
                intro = None
            if intro:
                body = f"{intro}\n{body}"
    if body is None and anchor_post is not None:
        stored = _strip_markup(anchor_post.get("body"))
        if stored:
            body = stored
            if intent in ("redo", "explain"):
                try:
                    from fallback import _looks_hindi
                    lang = "hi" if _looks_hindi(
                        qtext or "") else "en"
                except Exception:
                    lang = "en"
                try:
                    from human_brain import intro_line
                    intro = intro_line(intent, lang)
                except Exception:
                    intro = None
                if intro:
                    body = f"{intro}\n{body}"
    if body is None:
        return None
    conn = _connect()
    try:
        pid = _insert_post(conn, group_id, None, "ganitra", body,
                           reply_to=member_post["id"])
        conn.commit()
        return dict(conn.execute(
            "SELECT * FROM group_posts WHERE id = ?",
            (pid,)).fetchone())
    finally:
        conn.close()


def _check_peer_answer(group_id, question_post, peer_text):
    """Judge a peer answer against Ganitra's reference answer.
    Wrong → one polite correction post. Right, or unjudgeable
    (no numbers to compare, or Ganitra has no answer itself)
    → silence (None)."""
    reference = _reference_answer(group_id, question_post)
    if reference is None:
        return None
    ref_values = _values(reference)
    peer_values = _values(peer_text)
    if not ref_values or not peer_values:
        return None
    if any(v == ref_values[0] for v in peer_values):
        return None
    conn = _connect()
    try:
        pid = _insert_post(
            conn, group_id, None, "ganitra_note",
            _correction_body(question_post["body"], reference),
            reply_to=question_post["id"])
        conn.commit()
        return dict(conn.execute(
            "SELECT * FROM group_posts WHERE id = ?",
            (pid,)).fetchone())
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Reports + owner dashboard
# ---------------------------------------------------------------------------

def report_post(group_id, reporter_id, post_id, reason=""):
    conn = _connect()
    try:
        if not conn.execute(
                "SELECT 1 FROM group_members WHERE group_id = ? "
                "AND user_id = ?", (group_id, reporter_id)).fetchone():
            return False, "Tum is group ke member nahi ho."
        post = conn.execute(
            "SELECT id FROM group_posts WHERE id = ? AND "
            "group_id = ?", (post_id, group_id)).fetchone()
        if post is None:
            return False, "Message nahi mila."
        conn.execute(
            "INSERT INTO group_reports (group_id, post_id, "
            "reporter_id, reason, created_at) VALUES (?, ?, ?, "
            "?, ?)", (group_id, post_id, reporter_id,
                      (reason or "")[:200], int(time.time())))
        conn.commit()
        return True, None
    finally:
        conn.close()


def owner_overview():
    """Everything the owner dashboard shows: every group with
    its members and recent activity, plus all reports."""
    conn = _connect()
    try:
        groups = []
        for g in conn.execute(
                "SELECT * FROM study_groups ORDER BY "
                "created_at DESC"):
            g = dict(g)
            g["members"] = [dict(r) for r in conn.execute(
                "SELECT u.id, u.name, p.phone FROM group_members "
                "m JOIN users u ON u.id = m.user_id LEFT JOIN "
                "user_phones p ON p.user_id = u.id WHERE "
                "m.group_id = ? ORDER BY m.joined_at, u.id",
                (g["id"],))]
            g["recent"] = [dict(r) for r in conn.execute(
                "SELECT p.kind, p.body, p.created_at, "
                "u.name AS author_name FROM group_posts p LEFT "
                "JOIN users u ON u.id = p.author_id WHERE "
                "p.group_id = ? ORDER BY p.id DESC LIMIT 5",
                (g["id"],))]
            groups.append(g)
        reports = [dict(r) for r in conn.execute(
            "SELECT r.*, g.name AS group_name, p.body AS "
            "post_body, u.name AS reporter_name FROM "
            "group_reports r JOIN study_groups g ON g.id = "
            "r.group_id JOIN group_posts p ON p.id = r.post_id "
            "JOIN users u ON u.id = r.reporter_id ORDER BY "
            "r.id DESC LIMIT 100")]
        return groups, reports
    finally:
        conn.close()


ALLOWED_REACTIONS = ("👍", "❤️", "😂", "😮", "👏")


def toggle_reaction(group_id, user_id, post_id, emoji):
    """Wave 238: WhatsApp-style emoji reaction toggle.
    Same user + same emoji again removes it (no duplicates)."""
    if emoji not in ALLOWED_REACTIONS:
        return False, "Ye emoji allowed nahi hai."
    if not is_member(group_id, user_id):
        return False, "Tum is group ke member nahi ho."
    conn = _connect()
    try:
        if _is_closed(conn, group_id):
            return False, "Group band hai."
        post = conn.execute(
            "SELECT id FROM group_posts WHERE id = ? "
            "AND group_id = ?", (post_id, group_id)).fetchone()
        if post is None:
            return False, "Message nahi mila."
        cur = conn.execute(
            "DELETE FROM group_reactions WHERE post_id = ? "
            "AND user_id = ? AND emoji = ?",
            (post_id, user_id, emoji))
        if cur.rowcount == 0:
            conn.execute(
                "INSERT OR IGNORE INTO group_reactions "
                "(post_id, user_id, emoji, created_at) "
                "VALUES (?, ?, ?, ?)",
                (post_id, user_id, emoji, int(time.time())))
        conn.commit()
        return True, None
    finally:
        conn.close()


# --- Invite-link join (from group starter, 10 Dec 2026) ---
import secrets as _secrets

def _ensure_invite_column(conn):
    try:
        conn.execute("ALTER TABLE study_groups ADD COLUMN invite_code TEXT")
    except Exception:
        pass

def invite_code_for(group_id):
    """Return (creating if needed) the group's invite code."""
    conn = _connect()
    try:
        _ensure_invite_column(conn)
        row = conn.execute(
            "SELECT invite_code FROM study_groups WHERE id=?",
            (group_id,)).fetchone()
        if row is None:
            return None
        if row[0]:
            return row[0]
        code = _secrets.token_urlsafe(9)
        conn.execute(
            "UPDATE study_groups SET invite_code=? WHERE id=?",
            (code, group_id))
        conn.commit()
        return code
    finally:
        conn.close()

def join_by_invite(user_id, code):
    """Join a group via invite code. Returns (group, error)."""
    if get_phone(user_id) is None:
        return None, "Group join karne ke liye pehle apna mobile number add karo."
    conn = _connect()
    try:
        _ensure_invite_column(conn)
        row = conn.execute(
            "SELECT * FROM study_groups WHERE invite_code=? "
            "AND closed_at IS NULL", (code,)).fetchone()
        if row is None:
            return None, "Invite link sahi nahi hai."
        gid = row["id"]
        if is_member(gid, user_id):
            return dict(row), None
        count = conn.execute(
            "SELECT COUNT(*) FROM group_members WHERE group_id=?",
            (gid,)).fetchone()[0]
        if count + _pending_count(conn, gid) >= MAX_MEMBERS:
            return None, f"Group full hai ({MAX_MEMBERS} log)."
        conn.execute(
            "INSERT INTO group_members (group_id, user_id, "
            "added_by, joined_at) VALUES (?, ?, ?, ?)",
            (gid, user_id, row["admin_id"], int(time.time())))
        conn.commit()
        return dict(row), None
    finally:
        conn.close()


# --- Wave 270: pinned, polls, tasks, online (photo-complete) ---
def _ensure_extra(conn):
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS group_pins(group_id INTEGER PRIMARY KEY, post_id INTEGER);
    CREATE TABLE IF NOT EXISTS group_polls(id INTEGER PRIMARY KEY AUTOINCREMENT, group_id INTEGER, question TEXT, options TEXT, created_by INTEGER, created_at INTEGER);
    CREATE TABLE IF NOT EXISTS group_poll_votes(poll_id INTEGER, user_id INTEGER, choice INTEGER, PRIMARY KEY(poll_id,user_id));
    CREATE TABLE IF NOT EXISTS group_tasks(id INTEGER PRIMARY KEY AUTOINCREMENT, group_id INTEGER, title TEXT, created_by INTEGER, done_by INTEGER, created_at INTEGER);
    CREATE TABLE IF NOT EXISTS group_presence(group_id INTEGER, user_id INTEGER, seen_at INTEGER, PRIMARY KEY(group_id,user_id));
    """)

def _member_in_conn(conn, group_id, user_id):
    """Membership gate kept on the same DB connection as the operation."""
    return conn.execute(
        "SELECT 1 FROM group_members WHERE group_id=? AND user_id=?",
        (group_id, user_id)).fetchone() is not None


def touch_presence(group_id, user_id):
    conn=_connect()
    try:
        _ensure_extra(conn)
        if not _member_in_conn(conn, group_id, user_id):
            return 0
        conn.execute("INSERT OR REPLACE INTO group_presence VALUES (?,?,?)",(group_id,user_id,int(time.time()))); conn.commit()
        return conn.execute("SELECT COUNT(*) FROM group_presence p JOIN group_members m ON m.group_id=p.group_id AND m.user_id=p.user_id WHERE p.group_id=? AND p.seen_at>?",(group_id,int(time.time())-300)).fetchone()[0]
    finally: conn.close()


def pin_post(group_id, actor_id, post_id):
    conn=_connect()
    try:
        _ensure_extra(conn)
        g=_group_row(conn,group_id)
        if not g or not _member_in_conn(conn, group_id, actor_id) or g["admin_id"]!=actor_id:
            return False
        post=conn.execute("SELECT 1 FROM group_posts WHERE id=? AND group_id=?",(post_id,group_id)).fetchone()
        if post is None:
            return False
        conn.execute("INSERT OR REPLACE INTO group_pins VALUES (?,?)",(group_id,post_id)); conn.commit(); return True
    finally: conn.close()


def pinned_post(group_id, user_id=None):
    conn=_connect()
    try:
        _ensure_extra(conn)
        if user_id is None or not _member_in_conn(conn, group_id, user_id):
            return None
        r=conn.execute("SELECT p.* FROM group_pins gp JOIN group_posts p ON p.id=gp.post_id AND p.group_id=gp.group_id WHERE gp.group_id=?",(group_id,)).fetchone()
        return dict(r) if r else None
    finally: conn.close()


def _is_closed(conn, group_id):
    row = _group_row(conn, group_id)
    return row is None or bool(row["closed_at"])

def create_poll(group_id, user_id, question, options):
    import json as _j
    opts=[o.strip()[:80] for o in options if isinstance(o,str) and o.strip()][:4]
    if not isinstance(question,str) or not question.strip() or len(opts)<2: return False
    conn=_connect()
    try:
        _ensure_extra(conn)
        if not _member_in_conn(conn, group_id, user_id):
            return False
        if _is_closed(conn, group_id):
            return False
        conn.execute("INSERT INTO group_polls(group_id,question,options,created_by,created_at) VALUES (?,?,?,?,?)",(group_id,question.strip()[:200],_j.dumps(opts),user_id,int(time.time()))); conn.commit(); return True
    finally: conn.close()


def list_polls(group_id, user_id=None):
    import json as _j
    conn=_connect()
    try:
        _ensure_extra(conn)
        if user_id is None or not _member_in_conn(conn, group_id, user_id):
            return []
        out=[]
        for r in conn.execute("SELECT * FROM group_polls WHERE group_id=? ORDER BY id DESC LIMIT 10",(group_id,)):
            d=dict(r); d["options"]=_j.loads(d["options"])
            d["votes"]=[conn.execute("SELECT COUNT(*) FROM group_poll_votes WHERE poll_id=? AND choice=?",(d["id"],i)).fetchone()[0] for i in range(len(d["options"]))]
            out.append(d)
        return out
    finally: conn.close()


def vote_poll(group_id, poll_id, user_id, choice):
    conn=_connect()
    try:
        _ensure_extra(conn)
        if not _member_in_conn(conn, group_id, user_id):
            return False
        if _is_closed(conn, group_id):
            return False
        poll=conn.execute("SELECT options FROM group_polls WHERE id=? AND group_id=?",(poll_id,group_id)).fetchone()
        if poll is None:
            return False
        import json as _j
        try:
            options=_j.loads(poll["options"])
        except (TypeError, ValueError):
            return False
        if not isinstance(choice,int) or choice < 0 or choice >= len(options):
            return False
        conn.execute("INSERT OR REPLACE INTO group_poll_votes VALUES (?,?,?)",(poll_id,user_id,choice)); conn.commit(); return True
    finally: conn.close()


def add_task(group_id, user_id, title):
    if not isinstance(title,str) or not title.strip(): return False
    conn=_connect()
    try:
        _ensure_extra(conn)
        if not _member_in_conn(conn, group_id, user_id):
            return False
        if _is_closed(conn, group_id):
            return False
        conn.execute("INSERT INTO group_tasks(group_id,title,created_by,created_at) VALUES (?,?,?,?)",(group_id,title.strip()[:200],user_id,int(time.time()))); conn.commit(); return True
    finally: conn.close()


def list_tasks(group_id, user_id=None):
    conn=_connect()
    try:
        _ensure_extra(conn)
        if user_id is None or not _member_in_conn(conn, group_id, user_id):
            return []
        return [dict(r) for r in conn.execute("SELECT * FROM group_tasks WHERE group_id=? ORDER BY id DESC LIMIT 20",(group_id,))]
    finally: conn.close()


def done_task(group_id, task_id, user_id):
    conn=_connect()
    try:
        _ensure_extra(conn)
        if not _member_in_conn(conn, group_id, user_id):
            return False
        if _is_closed(conn, group_id):
            return False
        cur=conn.execute("UPDATE group_tasks SET done_by=? WHERE id=? AND group_id=?",(user_id,task_id,group_id))
        if cur.rowcount != 1:
            return False
        conn.commit(); return True
    finally: conn.close()


# ---------------------------------------------------------------------------
# Phase 1 (31 Dec 2026 order): typing indicator, AI-mute,
# admin edit (rename) / delete group.

def rename_group(group_id, actor_id, name):
    """Admin-only group rename. (ok, error)."""
    name = (name or "").strip()[:MAX_NAME_CHARS]
    if not name:
        return False, "Group ka naam likho."
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        if group["admin_id"] != actor_id:
            return False, "Sirf group admin hi naam badal sakta hai."
        conn.execute("UPDATE study_groups SET name = ? WHERE id = ?",
                     (name, group_id))
        conn.commit()
        return True, None
    finally:
        conn.close()


def set_ai_muted(group_id, actor_id, muted):
    """Admin-only AI-mute toggle. Muted = Ganitra group me chup."""
    conn = _connect()
    try:
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        if group["admin_id"] != actor_id:
            return False, "Sirf group admin hi Ganitra ko mute kar sakta hai."
        conn.execute("UPDATE study_groups SET ai_muted = ? WHERE id = ?",
                     (1 if muted else 0, group_id))
        conn.commit()
        return True, None
    finally:
        conn.close()


def delete_group(group_id, actor_id):
    """Admin-only hard delete: group + members + posts + extras."""
    conn = _connect()
    try:
        _ensure_extra(conn)
        group = _group_row(conn, group_id)
        if group is None:
            return False, "Group nahi mila."
        if group["admin_id"] != actor_id:
            return False, "Sirf group admin hi group delete kar sakta hai."
        conn.execute(
            "DELETE FROM group_reactions WHERE post_id IN "
            "(SELECT id FROM group_posts WHERE group_id = ?)", (group_id,))
        conn.execute("DELETE FROM group_reports WHERE group_id = ?", (group_id,))
        conn.execute("DELETE FROM group_pins WHERE group_id = ?", (group_id,))
        conn.execute(
            "DELETE FROM group_poll_votes WHERE poll_id IN "
            "(SELECT id FROM group_polls WHERE group_id = ?)", (group_id,))
        conn.execute("DELETE FROM group_polls WHERE group_id = ?", (group_id,))
        conn.execute("DELETE FROM group_tasks WHERE group_id = ?", (group_id,))
        conn.execute("DELETE FROM group_presence WHERE group_id = ?", (group_id,))
        conn.execute(
            "CREATE TABLE IF NOT EXISTS group_typing "
            "(group_id INTEGER, user_id INTEGER, typing_at INTEGER, "
            "PRIMARY KEY (group_id, user_id))")
        conn.execute("DELETE FROM group_typing WHERE group_id = ?", (group_id,))
        if conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' "
                "AND name='group_pending_phones'").fetchone():
            conn.execute(
                "DELETE FROM group_pending_phones WHERE group_id = ?",
                (group_id,))
        conn.execute("DELETE FROM group_posts WHERE group_id = ?", (group_id,))
        conn.execute("DELETE FROM group_members WHERE group_id = ?", (group_id,))
        conn.execute("DELETE FROM study_groups WHERE id = ?", (group_id,))
        conn.commit()
        return True, None
    finally:
        conn.close()


def touch_typing(group_id, user_id):
    """Member typing ping (composer input). Non-member: no-op."""
    conn = _connect()
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS group_typing "
            "(group_id INTEGER, user_id INTEGER, typing_at INTEGER, "
            "PRIMARY KEY (group_id, user_id))")
        if not _member_in_conn(conn, group_id, user_id):
            return False
        if _is_closed(conn, group_id):
            return False
        conn.execute(
            "INSERT OR REPLACE INTO group_typing VALUES (?, ?, ?)",
            (group_id, user_id, int(time.time())))
        conn.commit()
        return True
    finally:
        conn.close()


def typing_users(group_id, viewer_id, within_seconds=6):
    """Names of other members typing right now. Member-only."""
    conn = _connect()
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS group_typing "
            "(group_id INTEGER, user_id INTEGER, typing_at INTEGER, "
            "PRIMARY KEY (group_id, user_id))")
        if not _member_in_conn(conn, group_id, viewer_id):
            return []
        try:
            rows = conn.execute(
                "SELECT COALESCE(NULLIF(u.display_name, ''), u.name) "
                "FROM group_typing t "
                "JOIN users u ON u.id = t.user_id "
                "WHERE t.group_id = ? AND t.user_id != ? AND t.typing_at > ? "
                "ORDER BY t.typing_at",
                (group_id, viewer_id,
                 int(time.time()) - within_seconds)).fetchall()
            return [r[0] for r in rows]
        except Exception:
            pass
        rows = conn.execute(
            "SELECT u.name FROM group_typing t "
            "JOIN users u ON u.id = t.user_id "
            "WHERE t.group_id = ? AND t.user_id != ? AND t.typing_at > ? "
            "ORDER BY t.typing_at",
            (group_id, viewer_id, int(time.time()) - within_seconds)).fetchall()
        return [r[0] for r in rows]
    finally:
        conn.close()
