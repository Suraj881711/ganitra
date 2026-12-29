"""Conservative, maths-first analysis of a student's written question.

This module only classifies the request and surfaces missing context. It
never rewrites an equation, invents a value, or solves a problem.
"""
from __future__ import annotations

import re


_QUANTITY = re.compile(
    r"(?<![A-Za-z0-9_])[+-]?(?:\d+\s*/\s*\d+|\d+(?:\.\d+)?)"
    r"\s*(?:%|[A-Za-z°]+(?:\s*\^?\d+)?)?"
)
_CONDITION_WORDS = (
    "if ", "given ", "where ", "such that", "at least", "at most",
    "less than", "greater than", "not more than", "positive",
    "negative", "integer", "distinct", "real roots", "provided",
)


def _clean(text):
    return re.sub(r"\s+", " ", str(text or "")).strip()


def analyze_question(text, *, history_available=False, source="text",
                     ocr_confidence=None):
    """Return an auditable intent, quantities, conditions and missing data."""
    original = str(text or "")[:8000]
    clean = _clean(original)
    low = clean.casefold()

    if re.search(r"\b(prove|show that|verify|check whether)\b", low):
        action = "prove_or_check"
    elif re.search(r"\b(explain|why|how|samjhao|समझाओ)\b", low):
        action = "explain"
    elif re.search(r"\b(draw|plot|sketch)\b.*\b(graph|curve)\b|\bgraph of\b",
                   low):
        action = "visualise"
    elif re.search(r"\b(simplify|factorise|factorize)\b", low):
        action = "simplify"
    elif re.search(r"\b(differentiate|derivative)\b", low):
        action = "differentiate"
    elif re.search(r"\b(integrate|integration)\b", low):
        action = "integrate"
    else:
        action = "solve"

    quantities = [match.group(0).strip() for match in _QUANTITY.finditer(clean)]
    conditions = [
        part.strip() for part in re.split(r"[;\n]+", original)
        if any(word in part.casefold() for word in _CONDITION_WORDS)
    ]

    requested_outputs = []
    if re.search(r"\b(step|steps|step by step|working)\b", low):
        requested_outputs.append("steps")
    if re.search(r"\b(unit|units|cm|mm|metre|meter|kg|m/s)\b", low):
        requested_outputs.append("units")
    if re.search(r"\b(graph|plot|draw)\b", low):
        requested_outputs.append("graph")
    if re.search(r"\b(explain|reason|why)\b", low):
        requested_outputs.append("explanation")

    missing_information = []
    needs_clarification = False
    if ("rectangle" in low and "area" in low
            and not (re.search(r"\blength\b", low)
                     and re.search(r"\bbreadth\b|\bwidth\b", low))):
        missing_information.extend(["length", "breadth"])
        needs_clarification = True
    if (re.search(r"\b(this|that|it|above)\b", low)
            and not history_available and len(clean.split()) <= 5):
        missing_information = ["referenced_context"]
        needs_clarification = True

    return {
        "original_text": original,
        "normalized_text": clean,
        "action": action,
        "quantities": quantities,
        "conditions": conditions,
        "requested_outputs": requested_outputs,
        "missing_information": missing_information,
        "needs_clarification": needs_clarification,
        "source": str(source or "text"),
        "ocr_confidence": ocr_confidence,
    }


def clarification_question(analysis):
    """Return a short clarification only for a known missing requirement."""
    missing = (analysis or {}).get("missing_information") or []
    if "length" in missing and "breadth" in missing:
        return "Please provide the rectangle's length and breadth."
    if "referenced_context" in missing:
        return "Please share the question or context you want me to explain."
    return "Please provide the missing information so I can solve it accurately."


def compare_transcriptions(first, second):
    """Compare two OCR/transcription readings without choosing one silently."""
    left = _clean(first)
    right = _clean(second)
    agreement = left.casefold() == right.casefold()
    return {
        "agreement": agreement,
        "needs_student_confirmation": not agreement,
        "first": left,
        "second": right,
    }
