"""My Progress — user-scoped aggregation of durable learning records.

The module combines saved chat activity, assessment history and persistent
study sessions maintained by study_tracking.py. It does not infer elapsed
study time from page loads or fabricate missing history.

Data sources:

- the chats table (chats.py): every saved thread holds the
  student's turns ({"role": "user", "text"}) and Ganitra's
  replies ({"role": "bot", "data": <the /api/solve result>}),
  plus created_at / updated_at epoch seconds per thread.
  From it: questions asked (user turns — the same count
  accounts.questions_count feeds the menu), questions
  answered (bot results that answered the student's OWN
  question, per is_answered below), chat count, and a
  per-week activity series.
- the users table (accounts.py): the account's created_at
  ("learning since").

Assessment history is stored separately in accounts.user_test_reports.
New chat messages receive durable per-question timestamps, and active
study time is accumulated from authenticated, visible-tab heartbeats.
Legacy chat messages without timestamps remain explicitly undated.

Every query is scoped by user_id: a student only ever sees
their own record. A missing chats table (an account that
has never chatted) simply means zeroes, never an error —
the same defensive posture as accounts._chat_rows.
"""

import json
import sqlite3
import time
from datetime import datetime, timedelta

import accounts
import study_tracking

# Bot results whose fallback_kind means "the student's own
# question WAS answered": the taxonomy itself lives in
# accounts.is_answered_result since Wave 233 (ONE canonical
# definition, shared with the menu stats counter — see the
# note there). is_answered below delegates to it; the Wave-89
# wording of the taxonomy is preserved in accounts.py.
_WEEKS_SHOWN = 8


def is_answered(data):
    """True when one stored bot result answered the student's
    own question. Delegates to accounts.is_answered_result
    (Wave 233): the same predicate the menu's "questions
    solved" counter sums, applied to the record's data in
    either stored shape (the /api/solve payload the live
    client saves, or a bare result dict)."""
    return accounts.is_answered_result(data)


def _thread_rows(user_id):
    """(messages, created_at, updated_at) for the student's
    own threads only. [] when the chats table does not exist
    yet or cannot be read."""
    conn = sqlite3.connect(accounts.db_path())
    conn.row_factory = sqlite3.Row
    try:
        exists = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table'"
            " AND name = 'chats'").fetchone()
        if not exists:
            return []
        rows = conn.execute(
            "SELECT messages_json, created_at, updated_at"
            " FROM chats WHERE user_id = ?", (user_id,)).fetchall()
    except sqlite3.Error:
        return []
    finally:
        conn.close()
    threads = []
    for row in rows:
        try:
            data = json.loads(row["messages_json"] or "[]")
        except (ValueError, TypeError):
            data = []
        if not isinstance(data, list):
            data = []
        threads.append((data, row["created_at"] or 0,
                        row["updated_at"] or 0))
    return threads


def _week_start(ts):
    """The Monday (local time) of the week holding epoch `ts`,
    as a date."""
    day = datetime.fromtimestamp(ts).date()
    return day - timedelta(days=day.weekday())


def _thread_counts(messages):
    """(asked, answered) for ONE thread, paired question-wise.

    Answered pehle har answered bot turn ginta tha — ek hi
    sawal ke guided/follow-up/extra bot jawab bhi jud jaate
    the, isliye answered asked se zyada ho sakta tha aur
    Parent Report/Progress ka percent "kitne sahi hue" jaisa
    padhta tha. Ab ek sawal tabhi answered hai jab uske baad
    (agle sawal se pehle) ek asal jawab aaya ho; ek sawal ke
    extra bot jawab dobara nahi gine jaate. Server-slow retry
    se bana wahi sawal ka duplicate user bubble (bina jawab
    ke, lagataar) bhi ek hi sawal hai. Jawab ke BAAD wahi
    sawal phir poochhna naya sawal gina jayega."""
    asked = answered = 0
    pending_text = None  # jawab ka intezaar karta sawal
    for m in messages or []:
        if not isinstance(m, dict):
            continue
        if m.get("role") == "user":
            text = " ".join(
                str(m.get("text") or "").split()).casefold()
            if not text:
                continue
            if pending_text is not None and text == pending_text:
                continue  # retry duplicate, naya sawal nahi
            asked += 1
            pending_text = text
        elif m.get("role") == "bot":
            if pending_text is not None and is_answered(
                    m.get("data")):
                answered += 1
                pending_text = None
    return asked, answered


def weekly_series(threads, now=None):
    """Questions asked per week using per-question timestamps.

    Entirely legacy threads have no per-message timestamps, so their
    historical questions remain grouped in the thread's updated week.
    """
    now = time.time() if now is None else now
    current_start = _week_start(now)
    starts = [current_start - timedelta(weeks=i)
              for i in range(_WEEKS_SHOWN - 1, -1, -1)]
    counts = {start: 0 for start in starts}
    for messages, _created, updated in threads:
        user_messages = [
            message for message in messages or []
            if isinstance(message, dict)
            and message.get("role") == "user"
            and str(message.get("text") or "").strip()
        ]
        has_question_timestamps = any(
            isinstance(message.get("created_at"), (int, float))
            and message.get("created_at") > 0
            for message in user_messages)
        if not has_question_timestamps:
            # Backward-compatible aggregation for old chats. Do not
            # manufacture individual timestamps from updated_at.
            start = _week_start(updated)
            if start in counts:
                counts[start] += _thread_counts(messages)[0]
            continue

        pending_text = None
        for message in messages or []:
            if not isinstance(message, dict):
                continue
            role = message.get("role")
            if role == "user":
                question = " ".join(
                    str(message.get("text") or "").split()).casefold()
                if not question or question == pending_text:
                    continue
                pending_text = question
                stamp = message.get("created_at")
                if not isinstance(stamp, (int, float)) or stamp <= 0:
                    # A legacy bubble in a mixed thread has no exact date;
                    # keep it in the old thread-level bucket.
                    stamp = updated
                start = _week_start(stamp)
                if start in counts:
                    counts[start] += 1
            elif role == "bot" and pending_text is not None:
                if is_answered(message.get("data")):
                    pending_text = None
    busiest = max(counts.values()) if counts else 0
    return [{
        "label": start.strftime("%d %b"),
        "count": counts[start],
        "pct": round(100 * counts[start] / busiest) if busiest else 0,
        "current": start == current_start,
    } for start in starts]


def format_date(ts):
    """'16 Nov 2026' for an epoch-seconds timestamp (local
    time), or None for a missing/zero value."""
    if not ts:
        return None
    return datetime.fromtimestamp(ts).strftime("%d %b %Y")


def collect_progress(user_id, now=None):
    """The full account-side progress record for ONE student:
    totals, answered share and the weekly series, all from
    ONE parse of the student's own threads. Answered uses the
    canonical predicate (accounts.is_answered_result); the
    Parent Report and stats endpoint read this same record,
    so no surface can show a different number."""
    # Ek hi snapshot se saare count: asked/answered/chats/weeks
    # kabhi alag-alag source (fast counter vs thread parse) se
    # aakar disagree nahi karenge. Khaali user turn sawal nahi
    # hai — Recents me bhi wahi chat dikhti hai jisme asal
    # (non-empty) sawal ho, isliye chats bhi wahi gina jata hai.
    threads = _thread_rows(user_id)
    asked = answered = chats = 0
    for messages, _created, _updated in threads:
        thread_asked, thread_answered = _thread_counts(messages)
        asked += thread_asked
        answered += thread_answered
        if thread_asked:
            chats += 1
    question_history = []
    for messages, _created, _updated in threads:
        for message in messages or []:
            if (not isinstance(message, dict)
                    or message.get("role") != "user"):
                continue
            question = " ".join(str(message.get("text") or "").split())
            if not question:
                continue
            stamp = message.get("created_at")
            valid_stamp = (isinstance(stamp, (int, float)) and stamp > 0)
            question_history.append({
                "question": question[:240],
                "created_at": int(stamp) if valid_stamp else None,
                "created_text": (
                    datetime.fromtimestamp(stamp).strftime(
                        "%d %b %Y, %I:%M:%S %p")
                    if valid_stamp else None),
            })
    question_history.sort(
        key=lambda item: item["created_at"] or 0, reverse=True)
    study = study_tracking.summary(user_id)
    return {
        "asked": asked,
        "answered": answered,
        "chats": chats,
        "answered_pct": (min(100, round(100 * answered / asked))
                         if asked else 0),
        "weeks": weekly_series(threads, now=now),
        "study_seconds": study["study_seconds"],
        "study_minutes": study["study_minutes"],
        "question_history": question_history[:20],
    }
