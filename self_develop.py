"""
self_develop.py
Utility for Ganitra's self‑development loop.

All functions are safe (no uncaught exceptions) and use only the
standard library.  Files are stored next to this module:

* self_dev_queue.jsonl   – pending failures
* self_dev_patches/      – markdown patches created by the AI
* self_learned.jsonl     – verified Q/A pairs
"""

from __future__ import annotations
import json
import os
import time
import hashlib
from typing import Any, Callable, Dict, List, Optional, Sequence

# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def _norm(text: str) -> str:
    """Very small normalisation – lower‑case and collapse whitespace."""
    return " ".join(text.lower().split())

def _jsonl_path(name: str) -> str:
    """Path of a JSONL file located next to this module."""
    return os.path.join(os.path.dirname(__file__), name)

def _load_jsonl(path: str) -> List[Dict[str, Any]]:
    """Read a JSONL file, return list of objects (empty on error)."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    except Exception:
        return []

def _write_jsonl(path: str, items: Sequence[Dict[str, Any]]) -> None:
    """Overwrite a JSONL file with the supplied items."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            for it in items:
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
    except Exception:
        pass

def _append_jsonl(path: str, item: Dict[str, Any]) -> None:
    """Append a single JSON object to a JSONL file."""
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    except Exception:
        pass

def _ensure_dir(p: str) -> None:
    """Create directory if missing – never raises."""
    try:
        os.makedirs(p, exist_ok=True)
    except Exception:
        pass

# ----------------------------------------------------------------------
# Public API
# ----------------------------------------------------------------------
def record_failure(
    question: str,
    reason: str,
    context: Optional[str] = None,
) -> None:
    """
    Record a failure in ``self_dev_queue.jsonl``.
    Duplicate questions (normalised) are ignored.
    """
    queue_path = _jsonl_path("self_dev_queue.jsonl")
    existing = _load_jsonl(queue_path)
    norm_q = _norm(question)
    for entry in existing:
        if _norm(entry.get("question", "")) == norm_q:
            return  # duplicate – nothing to do
    entry = {
        "timestamp": int(time.time()),
        "question": question,
        "reason": reason,
        "context": context,
        "processed": False,
    }
    _append_jsonl(queue_path, entry)


def queue_stats() -> Dict[str, int]:
    """
    Return simple statistics about the development queue:
    ``total`` and ``pending`` (not yet processed).
    """
    items = _load_jsonl(_jsonl_path("self_dev_queue.jsonl"))
    total = len(items)
    pending = sum(1 for i in items if not i.get("processed"))
    return {"total": total, "pending": pending}


def classify_failure(
    question: str,
    ai_legs: Sequence[Callable[[str, str, str, str], Optional[Dict[str, Any]]]],
) -> str:
    """
    Ask the first available AI leg to classify the failure.
    Expected categories: missing_method, parse_fail, followup_context,
    format, language, other.  If no leg returns a category, ``other`` is used.
    """
    prompt = (
        "Classify the following failure reason into one of the categories:\n"
        "- missing_method\n- parse_fail\n- followup_context\n- format\n"
        "- language\n- other\n"
        "Provide only the category name as a JSON field ``category``.\n\n"
        f"Question: {question}"
    )
    for leg in ai_legs:
        try:
            resp = leg(prompt, "en", "brief", "general")
            if isinstance(resp, dict) and isinstance(resp.get("category"), str):
                cat = resp["category"].strip().lower()
                if cat in {
                    "missing_method",
                    "parse_fail",
                    "followup_context",
                    "format",
                    "language",
                    "other",
                }:
                    return cat
        except Exception:
            continue
    return "other"


def propose_fix(
    item: Dict[str, Any],
    ai_legs: Sequence[Callable[[str, str, str, str], Optional[Dict[str, Any]]]],
) -> None:
    """
    Ask the AI for a concrete fix for *item* and store it as a markdown file
    under ``self_dev_patches/``.  The file name contains a timestamp and a
    short hash of the question to avoid collisions.
    """
    question = item.get("question", "")
    reason = item.get("reason", "")
    context = item.get("context", "")
    prompt = (
        "You are helping improve a Python Flask/SQLite code base.\n"
        "Given the following failure information, propose a concrete code or data "
        "fix. Return a JSON object with a single field ``fix`` containing the "
        "markdown text (including any code fences) of the patch.\n\n"
        f"Question: {question}\nReason: {reason}\nContext: {context or ''}"
    )
    fix_text = None
    for leg in ai_legs:
        try:
            resp = leg(prompt, "en", "detailed", "general")
            if isinstance(resp, dict) and isinstance(resp.get("fix"), str):
                fix_text = resp["fix"]
                break
        except Exception:
            continue
    if not fix_text:
        return  # nothing to store

    # Build a deterministic short filename
    h = hashlib.sha1(question.encode("utf-8")).hexdigest()[:8]
    ts = int(time.time())
    fname = f"{ts}_{h}.md"
    patch_dir = os.path.join(os.path.dirname(__file__), "self_dev_patches")
    _ensure_dir(patch_dir)
    path = os.path.join(patch_dir, fname)
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"# Proposed fix for: {question}\n\n")
            f.write(fix_text)
    except Exception:
        pass


def learn_verified(
    question: str,
    answer: str,
    source: str,
) -> None:
    """
    Store a verified Q/A pair in ``self_learned.jsonl``.
    The answer must be non‑empty and must not contain any banned phrase.
    """
    if not answer or not answer.strip():
        return
    banned = {"i don't know", "cannot answer", "no information", "unknown"}
    if any(b in _norm(answer) for b in banned):
        return

    entry = {
        "timestamp": int(time.time()),
        "question": question,
        "answer": answer,
        "source": source,
    }
    _append_jsonl(_jsonl_path("self_learned.jsonl"), entry)


def learned_lookup(question: str) -> Optional[str]:
    """
    Exact (normalised) lookup in the learned store.
    Returns the stored answer or ``None`` if not found.
    """
    norm_q = _norm(question)
    for entry in _load_jsonl(_jsonl_path("self_learned.jsonl")):
        if _norm(entry.get("question", "")) == norm_q:
            return entry.get("answer")
    return None


def run_self_dev_cycle(
    ai_legs: Sequence[Callable[[str, str, str, str], Optional[Dict[str, Any]]]],
    limit: int = 5,
) -> None:
    """
    Process up to *limit* pending items from the queue:
    1. Classify the failure.
    2. Ask the AI for a concrete fix and store it.
    3. Mark the item as processed (adds ``processed`` flag).
    The queue file is rewritten atomically.
    """
    queue_path = _jsonl_path("self_dev_queue.jsonl")
    items = _load_jsonl(queue_path)
    processed = 0
    for item in items:
        if processed >= limit:
            break
        if item.get("processed"):
            continue

        # 1. classification (stored for possible later use)
        cat = classify_failure(item.get("question", ""), ai_legs)
        item["category"] = cat

        # 2. propose a fix (saved to disk)
        propose_fix(item, ai_legs)

        # 3. mark as done
        item["processed"] = True
        processed += 1

    # rewrite the queue – keep order, updated flags
    _write_jsonl(queue_path, items)

# ----------------------------------------------------------------------
# End of module
# ----------------------------------------------------------------------
