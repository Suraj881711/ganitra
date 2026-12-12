"""Central turn planner for Ganitra's human-like tutoring flow.

This module coordinates existing intelligence; it deliberately does not
reimplement solvers, memory stores, or language detectors. It provides one
stable place to prepare a student's message, classify its broad intent, and
build a bounded context window for the existing reasoning/teaching layers.
"""
from __future__ import annotations

import re
from typing import Any

_MAX_MESSAGE = 8000
_MAX_HISTORY = 8
_MAX_CONTEXT_CHARS = 1200


def _safe_text(value: Any, limit: int = _MAX_CONTEXT_CHARS) -> str:
    if not isinstance(value, str):
        return ""
    return re.sub(r"\s+", " ", value).strip()[:limit]


def _recent_context(history: Any) -> list[dict[str, str]]:
    """Keep only compact, plain-text prior turns; never trust arbitrary data."""
    if not isinstance(history, (list, tuple)):
        return []
    out = []
    # Session history is newest-first; expose the selected window to the tutor oldest-first.
    for item in reversed(list(history)[:_MAX_HISTORY]):
        if not isinstance(item, dict):
            continue
        question = _safe_text(item.get("question") or item.get("q"), 500)
        result = item.get("result")
        answer = item.get("answer")
        if isinstance(result, dict):
            answer = result.get("answer") or answer
        answer = _safe_text(answer, 500)
        if question:
            out.append({"question": question, "answer": answer})
    return out


def _classify_intent(message: str) -> str:
    """Conservative intent labels; specialised existing handlers remain owners."""
    text = message.lower().strip()
    if not text:
        return "empty"
    try:
        from human_brain import parse_human_followup
        followup = parse_human_followup(text)
        if followup in ("redo", "explain"):
            return followup
    except Exception:
        pass
    if re.search(
        r"\b(meri galti|galti kahan|check my work|check karo|"
        r"maine .* kiya|my solution)\b", text
    ):
        return "check_work"
    if re.search(r"\b(practice|quiz|test|worksheet|sawal do|questions do)\b", text):
        return "practice"
    if re.search(r"\b(notes|formula list|formulas|sutra)\b", text):
        return "study_material"
    if re.search(r"\b(what is|define|meaning of|kya hota|kise kahte|samjha do)\b", text):
        return "learn_concept"
    # A fresh mathematical payload takes priority over words such as
    # "samjhao" or "explain" attached to that same question.
    if re.search(r"\d|[=+*/^×÷√]", text):
        return "solve"
    if re.search(r"\b(explain|samjhao|samjha|why|kyun|kaise)\b", text):
        return "understand"
    if len(text.split()) >= 2:
        return "question"
    return "clarify"


def prepare_turn(message: Any, *, language: str | None = None,
                 student_class: Any = None, history: Any = None,
                 lang_request: str | None = None) -> dict[str, Any]:
    """Prepare one student turn without changing the student's displayed text.

    The original message is preserved. Normalisation is only for internal
    understanding and is idempotent, so callers may safely invoke this at
    more than one route boundary.
    """
    original = _safe_text(message, _MAX_MESSAGE)
    normalized = original
    try:
        from human_brain import normalize_human_text
        normalized = normalize_human_text(normalized)
    except Exception:
        pass
    try:
        from langdetect_local import normalize_hinglish_text
        normalized = normalize_hinglish_text(normalized)
    except Exception:
        pass
    normalized = _safe_text(normalized, _MAX_MESSAGE) or original
    context = _recent_context(history)
    intent = _classify_intent(normalized)
    plans = {
        "solve": ["understand", "extract_given_data", "choose_math_method",
                  "solve_deterministically", "verify", "teach"],
        "question": ["understand", "resolve_topic", "retrieve_knowledge",
                     "verify_facts", "explain"],
        "learn_concept": ["identify_concept", "retrieve_knowledge",
                          "check_example", "teach_at_class_level"],
        "understand": ["retrieve_recent_context", "locate_confusing_step",
                       "simplify_explanation", "check_understanding"],
        "explain": ["retrieve_recent_context", "identify_requested_detail",
                    "re_explain_with_smaller_steps"],
        "redo": ["retrieve_recent_context", "re_solve_independently",
                 "verify_again", "explain_correction"],
        "check_work": ["parse_student_work", "compare_each_step",
                       "locate_first_error", "teach_correction"],
        "practice": ["identify_topic_and_level", "generate_questions",
                     "verify_each_question_and_answer", "adapt_difficulty"],
        "study_material": ["identify_topic", "retrieve_verified_material",
                           "organise_for_class_level"],
        "clarify": ["identify_missing_information",
                    "ask_one_focused_question"],
        "empty": ["request_a_question"],
    }
    try:
        class_number = int(str(student_class).strip())
        if not 1 <= class_number <= 12:
            class_number = None
    except (TypeError, ValueError):
        class_number = None
    return {
        "original_text": original,
        "normalized_text": normalized,
        "intent": intent,
        "plan": list(plans.get(intent, ["understand", "retrieve_context",
                                         "reason", "verify", "respond"])),
        "language": language or "en",
        "language_request": lang_request,
        "student_class": class_number,
        "recent_context": context,
        "needs_context": bool(re.search(
            r"\b(it|that|this|previous|pichhle|pichla|uska|iska|"
            r"same|again|phir|dobara)\b", normalized.lower()
        )),
    }


def build_teacher_instruction(*, language: str | None = None,
                              student_class: Any = None,
                              intent: str | None = None,
                              plan: list[str] | None = None) -> str:
    """Shared teaching contract for all AI legs."""
    lang = (language or "en").lower()
    language_rule = (
        "Reply in natural Roman Hindi/Hinglish; do not switch to Devanagari."
        if lang in ("hi", "hinglish") else
        "Reply in the student's requested language and script."
    )
    try:
        cls = int(str(student_class).strip())
        class_rule = f"Teach at Indian school Class {cls} level."
        if not 1 <= cls <= 12:
            class_rule = ""
    except (TypeError, ValueError):
        class_rule = ""
    return " ".join(part for part in (
        "Act as Ganitra, a patient maths tutor and reasoning assistant.",
        (f"Current intent: {intent}. Follow this reasoning checklist: "
         + " -> ".join(plan)) if intent and plan else "",
        language_rule,
        class_rule,
        "First understand the exact intent and all given information.",
        "Do not silently change numbers, units, signs, variables, or conditions.",
        "For a solve request, show the relevant formula or operation, substitute the given values, calculate in ordered steps, and state the final answer clearly.",
        "Check arithmetic and whether the final answer satisfies the original question before responding.",
        "If essential information is missing or the question has multiple plausible meanings, ask one focused clarification instead of guessing.",
        "If the student asks for a hint, do not reveal the final answer.",
        "If the student is confused, explain the specific step in simpler language rather than repeating the same solution.",
        "Never invent a verification claim or pretend an unchecked answer is certain.",
    ) if part)
