"""Persistent, account-scoped student memory and adaptive maths guidance.

Stores only compact learning signals (topic, question, answer, outcome and
class); never stores provider prompts, credentials, or arbitrary chat payloads.
The API is deliberately small so chat routes and background jobs can share it.
"""
from __future__ import annotations

import json
import re
import sqlite3
import time
from typing import Any

import accounts

_SCHEMA = """
CREATE TABLE IF NOT EXISTS student_learning_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    chat_id TEXT NOT NULL DEFAULT '',
    topic TEXT NOT NULL,
    question TEXT NOT NULL,
    answer TEXT NOT NULL DEFAULT '',
    student_class INTEGER,
    outcome TEXT NOT NULL DEFAULT 'answered',
    mistake_type TEXT NOT NULL DEFAULT '',
    mistake_evidence TEXT NOT NULL DEFAULT '',
    corrected_step TEXT NOT NULL DEFAULT '',
    created_at REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_student_learning_user_time
ON student_learning_events(user_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_student_learning_user_chat_time
ON student_learning_events(user_id, chat_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_student_learning_user_topic
ON student_learning_events(user_id, topic, created_at DESC);
CREATE TABLE IF NOT EXISTS student_notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    created_at REAL NOT NULL,
    updated_at REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_student_notes_user_updated
ON student_notes(user_id, updated_at DESC);
CREATE TABLE IF NOT EXISTS student_saved_questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    question TEXT NOT NULL,
    answer TEXT NOT NULL DEFAULT '',
    created_at REAL NOT NULL,
    updated_at REAL NOT NULL,
    UNIQUE(user_id, question)
);
CREATE INDEX IF NOT EXISTS idx_saved_questions_user_updated
ON student_saved_questions(user_id, updated_at DESC);
CREATE TABLE IF NOT EXISTS student_assessment_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    assessment_id TEXT NOT NULL,
    source TEXT NOT NULL,
    score REAL NOT NULL,
    total REAL NOT NULL,
    student_class INTEGER,
    created_at REAL NOT NULL,
    UNIQUE(user_id, assessment_id)
);
CREATE INDEX IF NOT EXISTS idx_assessment_runs_user_time
ON student_assessment_runs(user_id, created_at DESC, id DESC);
"""

_TOPIC_RULES = (
    ("fractions", r"fraction|\bbhaag\b|\bansh\b|\bhar\b"),
    ("algebra", r"algebra|equation|\bsamikaran\b|variable|polynomial|\d\s*x\s*[=+\-]|\bx\s*[=+\-]"),
    ("geometry", r"geometry|triangle|circle|angle|area|perimeter|volume|\btrikon\b|\bvratt\b"),
    ("trigonometry", r"trigonometry|\bsin\b|\bcos\b|\btan\b|\btrig\b"),
    ("statistics", r"statistics|mean|median|mode|average|probability|\bdata\b"),
    ("number_system", r"integer|rational|irrational|decimal|\bnumber line\b|\bsankhya\b"),
    ("calculus", r"calculus|derivative|differentiat|integrat|limit|अवकलन"),
    ("arithmetic", r"add|addition|subtract|multiply|divide|plus|minus|jod|ghata|guna|bhaag|\d\s*[+×÷*/-]\s*\d"),
)


def _connect():
    conn = sqlite3.connect(accounts.db_path(), timeout=10)
    conn.row_factory = sqlite3.Row
    conn.executescript(_SCHEMA)
    # Additive, idempotent migration for databases created before mistake
    # intelligence existed. Never drop or rewrite existing student records.
    columns = {row["name"] for row in conn.execute(
        "PRAGMA table_info(student_learning_events)").fetchall()}
    for name, declaration in (
        ("mistake_type", "TEXT NOT NULL DEFAULT ''"),
        ("mistake_evidence", "TEXT NOT NULL DEFAULT ''"),
        ("corrected_step", "TEXT NOT NULL DEFAULT ''"),
    ):
        if name not in columns:
            conn.execute(
                "ALTER TABLE student_learning_events ADD COLUMN "
                + name + " " + declaration)
    return conn


def infer_topic(question: Any) -> str:
    text = str(question or "").lower()
    for topic, pattern in _TOPIC_RULES:
        if re.search(pattern, text, re.I):
            return topic
    return "general_maths"


def _clean(value: Any, limit: int = 800) -> str:
    if not isinstance(value, str):
        return ""
    return re.sub(r"\s+", " ", value).strip()[:limit]


def record_turn(user_id: Any, question: Any, result: Any, *,
                chat_id: Any = "", student_class: Any = None,
                outcome: str = "answered", mistake_type: str = "",
                mistake_evidence: str = "", corrected_step: str = "",
                now: float | None = None) -> bool:
    """Persist one student's completed learning turn. Anonymous turns are ignored."""
    uid = _clean(str(user_id or ""), 128)
    # Preserve the student's original bounded question text (including
    # meaningful trailing spacing at the storage boundary); normalise
    # internal whitespace without stripping the final character.
    q = (re.sub(r"\s+", " ", question).lstrip()[:800]
         if isinstance(question, str) else "")
    if not uid or not q.strip() or not isinstance(result, dict):
        return False
    answer = _clean(result.get("answer"), 1200)
    if not answer or result.get("op") == "error":
        return False
    try:
        cls = int(student_class) if student_class is not None else None
        if cls is not None and not 1 <= cls <= 12:
            cls = None
    except (TypeError, ValueError):
        cls = None
    allowed = {"answered", "correct", "incorrect", "needs_help"}
    status = outcome if outcome in allowed else "answered"
    conn = _connect()
    try:
        allowed_mistakes = {
            "calculation_error", "sign_error", "formula_error",
            "conceptual_error", "procedural_error", "unknown",
        }
        category = (mistake_type if mistake_type in allowed_mistakes else "")
        conn.execute(
            "INSERT INTO student_learning_events"
            "(user_id,chat_id,topic,question,answer,student_class,outcome,"
            "mistake_type,mistake_evidence,corrected_step,created_at) "
            "VALUES(?,?,?,?,?,?,?,?,?,?,?)",
            (uid, _clean(str(chat_id or ""), 80), infer_topic(q), q,
             answer, cls, status, category, _clean(mistake_evidence, 300),
             _clean(corrected_step, 300),
             time.time() if now is None else float(now)))
        conn.commit()
        return True
    finally:
        conn.close()


def record_assessment(user_id: Any, question: Any, *, is_correct: bool,
                      student_class: Any = None, chat_id: Any = "",
                      mistake_type: str = "", mistake_evidence: str = "",
                      corrected_step: str = "",
                      now: float | None = None) -> bool:
    """Record an explicit student attempt result; do not infer correctness from a bot reply."""
    status = "correct" if is_correct else "incorrect"
    return record_turn(
        user_id, question, {"answer": "Student attempt recorded"},
        chat_id=chat_id, student_class=student_class,
        outcome=status, mistake_type=mistake_type,
        mistake_evidence=mistake_evidence,
        corrected_step=corrected_step, now=now)


def get_context(user_id: Any, *, chat_id: Any = "", limit: int = 5) -> list[dict]:
    """Return recent memory for this account, preferring this chat, then same-user history."""
    uid = _clean(str(user_id or ""), 128)
    if not uid:
        return []
    limit = max(1, min(int(limit), 10))
    conn = _connect()
    try:
        # Chat context is a privacy boundary: never borrow turns
        # from another chat, even when the account is the same.
        if chat_id:
            rows = conn.execute(
                "SELECT topic,question,answer,student_class,outcome,created_at "
                "FROM student_learning_events WHERE user_id=? AND chat_id=? "
                "ORDER BY created_at DESC LIMIT ?",
                (uid, _clean(str(chat_id), 80), limit)
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT topic,question,answer,student_class,outcome,created_at "
                "FROM student_learning_events WHERE user_id=? "
                "ORDER BY created_at DESC LIMIT ?", (uid, limit)
            ).fetchall()
        return [dict(row) for row in reversed(rows)]
    finally:
        conn.close()


def learning_profile(user_id: Any, *, limit: int = 200) -> dict:
    """Summarise only explicit assessment outcomes; bot answers are not student scores."""
    uid = _clean(str(user_id or ""), 128)
    if not uid:
        return {"assessed": 0, "topics": [], "weak_topics": []}
    try:
        limit = max(1, min(int(limit), 1000))
    except (TypeError, ValueError):
        limit = 200
    conn = _connect()
    try:
        # Bound profile work to the most recent assessed attempts. The
        # id tie-breaker makes equal-timestamp submissions deterministic.
        rows = conn.execute(
            "SELECT topic, outcome, COUNT(*) AS n FROM ("
            " SELECT topic, outcome FROM student_learning_events "
            " WHERE user_id=? AND outcome IN ('correct','incorrect') "
            " ORDER BY created_at DESC, id DESC LIMIT ?"
            ") GROUP BY topic,outcome", (uid, limit)
        ).fetchall()
    finally:
        conn.close()
    totals = {}
    for row in rows:
        bucket = totals.setdefault(row["topic"], {"correct": 0, "incorrect": 0})
        bucket[row["outcome"]] = int(row["n"])
    topics = []
    for topic, counts in totals.items():
        n = counts["correct"] + counts["incorrect"]
        rate = counts["correct"] / n if n else 0.0
        topics.append({"topic": topic, **counts, "attempts": n,
                       "accuracy": rate})
    topics.sort(key=lambda item: (item["accuracy"], -item["attempts"], item["topic"]))
    assessed = sum(item["attempts"] for item in topics)
    weak = [item for item in topics if item["attempts"] >= 2
            and item["accuracy"] < 0.7]
    return {"assessed": assessed, "topics": topics, "weak_topics": weak}


def recommend_practice(user_id: Any, *, student_class: Any = None,
                       count: int = 5) -> list[dict]:
    """Return transparent, class-aware practice targets ordered by observed weakness."""
    profile = learning_profile(user_id)
    try:
        cls = int(student_class) if student_class is not None else None
        if cls is not None and not 1 <= cls <= 12:
            cls = None
    except (TypeError, ValueError):
        cls = None
    targets = profile["weak_topics"] or [
        {"topic": item["topic"], "accuracy": item["accuracy"]}
        for item in profile["topics"][:3]
    ]
    if not targets:
        return [{"topic": "general_maths", "reason": "No assessed topic yet; start with a short diagnostic set.",
                 "student_class": cls, "question_count": max(1, min(int(count), 10))}]
    return [{
        "topic": item["topic"],
        "reason": ("Needs revision: observed accuracy is "
                   + str(round(item["accuracy"] * 100)) + "%.")
                  if item["topic"] in {x["topic"] for x in profile["weak_topics"]}
                  else "Keep this topic active with spaced practice.",
        "student_class": cls,
        "question_count": max(1, min(int(count), 10)),
    } for item in targets[:max(1, min(int(count), 10))]]


def topic_difficulty(user_id: Any, topic: Any, *, window: int = 5) -> dict:
    """Choose practice level from the latest graded attempts only."""
    uid = _clean(str(user_id or ""), 128)
    name = _clean(str(topic or ""), 80)
    try:
        window = max(3, min(int(window), 20))
    except (TypeError, ValueError):
        window = 5
    if not uid or not name:
        return {"difficulty": "easy", "attempts": 0, "accuracy": None,
                "reason": "Not enough graded attempts."}
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT outcome FROM student_learning_events "
            "WHERE user_id=? AND topic=? AND outcome IN ('correct','incorrect') "
            "ORDER BY created_at DESC,id DESC LIMIT ?",
            (uid, name, window)).fetchall()
    finally:
        conn.close()
    outcomes = [row["outcome"] for row in rows]
    n = len(outcomes)
    accuracy = (sum(x == "correct" for x in outcomes) / n if n else None)
    if n < 3:
        return {"difficulty": "easy", "attempts": n, "accuracy": accuracy,
                "reason": "Build a reliable baseline with a few graded attempts."}
    if accuracy >= 0.8:
        level, reason = "hard", "Recent accuracy is at least 80%; increase the challenge."
    elif accuracy <= 0.4:
        level, reason = "easy", "Recent accuracy is 40% or lower; reinforce fundamentals."
    else:
        level, reason = "medium", "Recent accuracy is developing; keep practising at medium level."
    return {"difficulty": level, "attempts": n, "accuracy": accuracy, "reason": reason}


def learning_insights(user_id: Any, *, limit: int = 200) -> dict:
    """Separate accumulated mistakes from assessed progress and recent trend."""
    profile = learning_profile(user_id, limit=limit)
    uid = _clean(str(user_id or ""), 128)
    if not uid:
        return {**profile, "mistake_history": [], "progress": {
            "recent_accuracy": None, "previous_accuracy": None,
            "trend": "not_enough_data"}}
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT topic,outcome FROM student_learning_events "
            "WHERE user_id=? AND outcome IN ('correct','incorrect') "
            "ORDER BY created_at DESC,id DESC LIMIT 20", (uid,)).fetchall()
        mistake_rows = conn.execute(
            "SELECT topic,COUNT(*) AS n FROM student_learning_events "
            "WHERE user_id=? AND outcome='incorrect' GROUP BY topic",
            (uid,)).fetchall()
        mistake_type_rows = conn.execute(
            "SELECT mistake_type,COUNT(*) AS n "
            "FROM student_learning_events WHERE user_id=? "
            "AND outcome='incorrect' AND mistake_type<>'' "
            "GROUP BY mistake_type ORDER BY n DESC,mistake_type",
            (uid,)).fetchall()
    finally:
        conn.close()
    outcomes = [dict(row) for row in rows]
    recent, previous = outcomes[:10], outcomes[10:20]
    def accuracy(items):
        return (sum(x["outcome"] == "correct" for x in items) / len(items)
                if items else None)
    recent_accuracy, previous_accuracy = accuracy(recent), accuracy(previous)
    if recent_accuracy is None or previous_accuracy is None:
        trend = "not_enough_data"
    elif recent_accuracy >= previous_accuracy + 0.1:
        trend = "improving"
    elif recent_accuracy <= previous_accuracy - 0.1:
        trend = "declining"
    else:
        trend = "steady"
    mistakes = {row["topic"]: int(row["n"]) for row in mistake_rows}
    mistake_history = [{"topic": topic, "incorrect_attempts": count}
                       for topic, count in sorted(mistakes.items(),
                                                  key=lambda pair: (-pair[1], pair[0]))]
    mistake_types = [
        {"type": row["mistake_type"], "count": int(row["n"])}
        for row in mistake_type_rows
    ]
    return {**profile, "mistake_history": mistake_history,
            "mistake_types": mistake_types, "progress": {
        "graded_attempts": len(outcomes), "recent_accuracy": recent_accuracy,
        "previous_accuracy": previous_accuracy, "trend": trend}}


def _catalog_practice(user_id: Any, cls: int, profile: dict, count: int, seed: int | None) -> dict:
    """Serve class-matched, pre-verified topic starters when no fresh template exists.

    These are existing curriculum examples whose answer is stored with the
    topic card; this fallback never fabricates a new question or answer.
    """
    import random
    import re
    from topics_data import TOPICS_BY_CLASS
    catalog = list(TOPICS_BY_CLASS.get(cls, []))
    if cls <= 5:
        from topics_banda import TOPICS_BANDA
        catalog = list(TOPICS_BANDA.get(cls, []))
    elif cls in (9, 10):
        from topics_bandb import TOPICS_BY_CLASS_BANDB
        catalog = list(TOPICS_BY_CLASS_BANDB.get(cls, []))
    elif cls in (11, 12):
        from topics_bandc import TOPICS_BANDC
        catalog = list(TOPICS_BANDC.get(cls, []))
    if not catalog:
        return {"status": "no_verified_questions", "student_class": cls,
                "items": [], "plan": [], "general": False}
    targets = profile.get("weak_topics") or profile.get("topics", [])
    target_names = [str(x.get("topic", "")).lower() for x in targets]
    def tokens(value):
        return set(re.findall(r"[a-z0-9]+", str(value or "").lower()))
    selected = []
    for target in target_names:
        wanted = tokens(target)
        ranked = []
        for item in catalog:
            haystack = tokens(item.get("slug", "") + " " + item.get("name", ""))
            overlap = len(wanted & haystack) / max(1, len(wanted))
            if overlap >= 0.5:
                ranked.append((overlap, item))
        for _score, item in sorted(ranked, key=lambda x: (-x[0], x[1].get("slug", ""))):
            if item not in selected:
                selected.append(item)
    # If the student's topic label is not represented in the curriculum
    # catalog, offer a diagnostic from the same class rather than another
    # class's question or a falsely labelled topic.
    if not selected:
        selected = list(catalog)
    rng = random.Random(seed)
    rng.shuffle(selected)
    items = []
    for topic in selected[:count]:
        if not isinstance(topic.get("starter"), str) or not topic["starter"].strip():
            continue
        if not isinstance(topic.get("answer"), str) or not topic["answer"].strip():
            continue
        items.append({
            "topic": topic.get("name", topic.get("slug", "mathematics")),
            "question": topic["starter"], "answer": topic["answer"],
            "steps": list(topic.get("steps") or []),
            "difficulty": "easy", "class_num": cls,
            "source": "verified_curriculum_starter", "verified": True,
            "topic_slug": topic.get("slug"),
        })
    return {"status": "ok" if items else "no_verified_questions",
            "student_class": cls, "items": items,
            "plan": [{"topic": x["topic"], "allocated": 1, "served": 1}
                      for x in items], "general": not bool(target_names)}

def generate_adaptive_practice(user_id: Any, *, student_class: Any = None,
                               count: int = 5, seed: int | None = None) -> dict:
    """Build verified, class-matched weak-topic practice for Classes 3–12.

    Classes 6–10 use exact-question generators. Classes 3–5 and 11–12
    fall back to pre-verified curriculum starters from the same class;
    no question is silently relabelled from another grade.
    """
    try:
        cls = int(student_class)
    except (TypeError, ValueError):
        cls = None
    count = max(1, min(int(count), 10))
    if cls not in range(3, 13):
        return {"status": "unsupported_class", "student_class": cls,
                "items": [], "plan": [],
                "message": "Select a valid class from 3 to 12."}
    profile = learning_profile(user_id)
    if cls not in (6, 7, 8, 9, 10):
        return _catalog_practice(user_id, cls, profile, count, seed)
    aliases = {"fractions": "arithmetic", "number_system": "arithmetic",
               "trigonometry": "trig", "statistics": "stats"}
    mistakes = []
    difficulty_by_topic = {}
    priority = {"easy": 0, "medium": 1, "hard": 2}
    for row in profile["topics"]:
        source_topic = row["topic"]
        topic = aliases.get(source_topic, source_topic)
        mistakes.extend({"topic": topic} for _ in range(row["incorrect"]))
        level = topic_difficulty(user_id, source_topic)["difficulty"]
        previous = difficulty_by_topic.get(topic, "hard")
        difficulty_by_topic[topic] = (
            level if priority[level] < priority[previous] else previous)
    import weak_practice
    built = weak_practice.build_weak_set(
        mistakes, cls, count=count, seed=seed,
        difficulty_by_topic=difficulty_by_topic)
    if not built.get("items") or (built.get("general") and profile.get("weak_topics")):
        return _catalog_practice(user_id, cls, profile, count, seed)
    return {"status": "ok" if built.get("items") else "no_verified_questions",
            "student_class": cls, "items": built.get("items", []),
            "plan": built.get("plan", []), "general": built.get("general", False)}

def create_note(user_id: Any, title: Any, body: Any, *,
                now: float | None = None) -> int | None:
    """Create a private note owned by one authenticated account."""
    uid = _clean(str(user_id or ""), 128)
    heading = _clean(title, 120)
    content = _clean(body, 12000)
    if not uid or not heading or not content:
        return None
    stamp = time.time() if now is None else float(now)
    conn = _connect()
    try:
        cur = conn.execute(
            "INSERT INTO student_notes(user_id,title,body,created_at,updated_at) "
            "VALUES(?,?,?,?,?)", (uid, heading, content, stamp, stamp))
        conn.commit()
        return int(cur.lastrowid)
    finally:
        conn.close()


def list_notes(user_id: Any, *, limit: int = 100) -> list[dict]:
    uid = _clean(str(user_id or ""), 128)
    if not uid:
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT id,title,body,created_at,updated_at FROM student_notes "
            "WHERE user_id=? ORDER BY updated_at DESC LIMIT ?",
            (uid, max(1, min(int(limit), 200)))
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def delete_note(user_id: Any, note_id: Any) -> bool:
    uid = _clean(str(user_id or ""), 128)
    try:
        nid = int(note_id)
    except (TypeError, ValueError):
        return False
    if not uid or nid <= 0:
        return False
    conn = _connect()
    try:
        cur = conn.execute(
            "DELETE FROM student_notes WHERE id=? AND user_id=?",
            (nid, uid))
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()


def record_assessment_run(user_id: Any, assessment_id: Any,
                          source: Any, score: Any, total: Any, *,
                          student_class: Any = None,
                          now: float | None = None) -> bool:
    """Persist a server-graded assessment summary once per student/run."""
    uid = _clean(str(user_id or ""), 128)
    run_id = _clean(str(assessment_id or ""), 100)
    label = _clean(str(source or ""), 80)
    try:
        earned, possible = float(score), float(total)
    except (TypeError, ValueError):
        return False
    if (not uid or not run_id or not label or possible <= 0
            or earned < 0 or earned > possible):
        return False
    try:
        cls = int(student_class) if student_class is not None else None
        if cls is not None and not 1 <= cls <= 12:
            cls = None
    except (TypeError, ValueError):
        cls = None
    stamp = time.time() if now is None else float(now)
    conn = _connect()
    try:
        cur = conn.execute(
            "INSERT OR IGNORE INTO student_assessment_runs"
            "(user_id,assessment_id,source,score,total,student_class,created_at) "
            "VALUES(?,?,?,?,?,?,?)",
            (uid, run_id, label, earned, possible, cls, stamp))
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()


def list_assessment_runs(user_id: Any, *, limit: int = 50) -> list[dict]:
    uid = _clean(str(user_id or ""), 128)
    if not uid:
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT assessment_id,source,score,total,student_class,created_at "
            "FROM student_assessment_runs WHERE user_id=? "
            "ORDER BY created_at DESC,id DESC LIMIT ?",
            (uid, max(1, min(int(limit), 200)))).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def save_question(user_id: Any, question: Any, answer: Any = "",
                 *, now: float | None = None) -> int | None:
    """Save a question privately; repeated saves update its answer."""
    uid = _clean(str(user_id or ""), 128)
    q = _clean(question, 2000)
    a = _clean(answer, 4000)
    if not uid or not q:
        return None
    stamp = time.time() if now is None else float(now)
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO student_saved_questions"
            "(user_id,question,answer,created_at,updated_at) "
            "VALUES(?,?,?,?,?) ON CONFLICT(user_id,question) DO UPDATE SET "
            "answer=excluded.answer,updated_at=excluded.updated_at",
            (uid, q, a, stamp, stamp))
        row = conn.execute(
            "SELECT id FROM student_saved_questions "
            "WHERE user_id=? AND question=?", (uid, q)).fetchone()
        conn.commit()
        return int(row["id"]) if row else None
    finally:
        conn.close()


def list_saved_questions(user_id: Any, *, limit: int = 200) -> list[dict]:
    uid = _clean(str(user_id or ""), 128)
    if not uid:
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT id,question,answer,created_at,updated_at "
            "FROM student_saved_questions WHERE user_id=? "
            "ORDER BY updated_at DESC,id DESC LIMIT ?",
            (uid, max(1, min(int(limit), 500)))).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def delete_saved_question(user_id: Any, question_id: Any) -> bool:
    uid = _clean(str(user_id or ""), 128)
    try:
        qid = int(question_id)
    except (TypeError, ValueError):
        return False
    if not uid or qid <= 0:
        return False
    conn = _connect()
    try:
        cur = conn.execute(
            "DELETE FROM student_saved_questions WHERE id=? AND user_id=?",
            (qid, uid))
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()


def platform_analytics() -> dict:
    """Return aggregate platform counters only; never expose student identities."""
    conn = _connect()
    try:
        events = conn.execute(
            "SELECT COUNT(*) AS total, "
            "COUNT(DISTINCT user_id) AS students FROM student_learning_events"
        ).fetchone()
        assessments = conn.execute(
            "SELECT COUNT(*) AS total, "
            "SUM(CASE WHEN outcome='correct' THEN 1 ELSE 0 END) AS correct "
            "FROM student_learning_events "
            "WHERE outcome IN ('correct','incorrect')"
        ).fetchone()
        notes = conn.execute(
            "SELECT COUNT(*) AS total FROM student_notes"
        ).fetchone()
        topics = conn.execute(
            "SELECT topic, COUNT(*) AS attempts FROM student_learning_events "
            "WHERE outcome IN ('correct','incorrect') "
            "GROUP BY topic ORDER BY attempts DESC LIMIT 20"
        ).fetchall()
    finally:
        conn.close()
    return {
        "students_with_learning_events": int(events["students"] or 0),
        "learning_events": int(events["total"] or 0),
        "assessments": int(assessments["total"] or 0),
        "correct_assessments": int(assessments["correct"] or 0),
        "private_notes": int(notes["total"] or 0),
        "topics": [dict(row) for row in topics],
    }


def update_note(user_id: Any, note_id: Any, title: Any, body: Any, *,
                now: float | None = None) -> bool:
    """Update a note only when it belongs to the authenticated account."""
    uid = _clean(str(user_id or ""), 128)
    heading = _clean(title, 120)
    content = _clean(body, 12000)
    try:
        nid = int(note_id)
    except (TypeError, ValueError):
        return False
    if not uid or nid <= 0 or not heading or not content:
        return False
    stamp = time.time() if now is None else float(now)
    conn = _connect()
    try:
        cur = conn.execute(
            "UPDATE student_notes SET title=?, body=?, updated_at=? "
            "WHERE id=? AND user_id=?",
            (heading, content, stamp, nid, uid))
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()
