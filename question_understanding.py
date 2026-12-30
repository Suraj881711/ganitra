"""Deep Question Understanding (DQI) — conservative pre-solver analysis.

This module keeps the current DQI response while exposing the legacy
question-understanding helpers used by existing callers and tests. It does
not solve or repair mathematical content.
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from typing import Optional

MAX_INPUT_CHARS = 8000
_NUMBER = re.compile(r"(?<![A-Za-z])(?:\d+\s*/\s*\d+|\d+(?:\.\d+)?)(?![A-Wa-w])")
_QUESTION_SPLIT = re.compile(r"(?:\n+|(?<=[?])\s+|(?<=\d[.)])\s+(?=(?:Q(?:uestion)?\s*)?\d+[.)]))", re.I)
_INTENT_PATTERNS = (
    ("prove", r"\b(prove|show that| सिद्ध|सिद्ध करो)\b"),
    ("explain", r"\b(explain|why|how|samjhao|समझाओ|कारण बताओ)\b"),
    ("evaluate", r"\b(evaluate|find the value|value of|maan nikalo|मान निकालो)\b"),
    ("solve", r"\b(solve|find x|find the roots|हल करो|ज्ञात करो)\b"),
    ("simplify", r"\b(simplify|सरल करो|saral karo)\b"),
    ("differentiate", r"\b(differentiate|derivative|avkalan)\b"),
    ("integrate", r"\b(integrate|integration|समाकलन)\b"),
    ("graph", r"\b(plot|draw the graph|graph of|ग्राफ)\b"),
    ("compare", r"\b(compare|difference between|तुलना)\b"),
)
_CONDITION_MARKERS = (
    "if ", "given ", "where ", "such that", "provided", "at least",
    "at most", "less than", "greater than", "not more than",
    "integer", "positive", "negative", "distinct", "real roots",
    "x >", "x <", "x =", "jab", "yadi", "agar", "मान लें",
    "जहाँ", "यदि", "कम से कम", "अधिकतम",
)
_AMBIGUOUS_MARKERS = (
    (re.compile(r"(?:^|[=(,])\s*[+-]\s*(?:$|[=,)])"), "operator_without_operand",
     "An operator appears without a clearly attached operand."),
    (re.compile(r"\b(?:between|from)\s*$", re.I), "unfinished_range",
     "A range is introduced but its endpoint is missing."),
    (re.compile(r"\b(?:if|given|where)\s*$", re.I), "unfinished_condition",
     "A condition is introduced but not completed."),
    (re.compile(r"(?:=|≤|≥|<|>)\s*$"), "unfinished_relation",
     "A mathematical relation has no right-hand expression."),
)
_QUANTITY = re.compile(
    r"(?<![A-Za-z0-9_])[-+]?(?:\d+\s*/\s*\d+|\d+(?:\.\d+)?)(?:\s*(?:%|[A-Za-z°][A-Za-z0-9°^/]*)?)"
)
_CONTEXT_REFERENCE = re.compile(
    r"\b(this|that|these|those|it|above|same|previous|iske|isko|uska|yeh|ye|woh)\b",
    re.I,
)


@dataclass
class QuestionAnalysis:
    original_text: str
    normalized_text: str
    language_hint: str
    source: str
    ocr_confidence: Optional[float]
    intent: str
    intent_confidence: float
    question_count: int
    subquestions: list[str] = field(default_factory=list)
    numbers: list[str] = field(default_factory=list)
    conditions: list[str] = field(default_factory=list)
    ambiguity_codes: list[str] = field(default_factory=list)
    ambiguity_notes: list[str] = field(default_factory=list)
    needs_clarification: bool = False
    clarification_reason: Optional[str] = None
    safe_to_route: bool = True

    def to_dict(self):
        return asdict(self)


def _normalise_surface(text: str) -> str:
    # Surface-only cleanup: preserve every digit, sign, variable and word.
    text = text.replace("\u2212", "-").replace("\u2013", "-")
    text = text.replace("\u00d7", "*").replace("\u00f7", "/")
    text = re.sub(r"[\t\r]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    return re.sub(r" {2,}", " ", text).strip()


def _language_hint(text: str) -> str:
    if re.search(r"[\u0900-\u097f]", text):
        return "hi"
    low = text.lower()
    if re.search(r"\b(ka|ki|ke|hai|hain|aur|karo|nikalo|kitna|samjhao)\b", low):
        return "hinglish"
    return "en"


def _split_questions(text: str) -> list[str]:
    # Split only on strong boundaries. A comma is deliberately not a boundary.
    parts = [p.strip(" \n\t-") for p in _QUESTION_SPLIT.split(text)]
    return [p for p in parts if p]


def _legacy_action(text: str, intent: str) -> str:
    """Map DQI intent to the established action vocabulary."""
    low = text.lower()
    if intent == "prove" or re.search(r"\b(prove|show that)\b", low):
        return "prove_or_check"
    if intent == "graph" or re.search(r"\b(draw|plot)\b.*\b(graph)\b|\bgraph of\b", low):
        return "visualise"
    if intent == "explain":
        return "explain"
    if intent in {"solve", "evaluate", "simplify", "differentiate", "integrate"}:
        return "solve"
    if re.search(r"\b(find|calculate|compute|determine|area|perimeter|mean)\b", low):
        return "solve"
    return "unknown"


def _requested_outputs(text: str) -> list[str]:
    low = text.lower()
    outputs = []
    if re.search(r"\b(step\s*[- ]?\s*by\s*[- ]?\s*step|show steps|with steps|steps)\b", low):
        outputs.append("steps")
    if re.search(r"\b(units?|unit conversion|with units)\b", low):
        outputs.append("units")
    if re.search(r"\b(explain|explanation|reasoning|why)\b", low):
        outputs.append("explanation")
    if re.search(r"\b(graph|plot)\b", low):
        outputs.append("graph")
    return outputs


def _missing_rectangle_dimensions(text: str) -> bool:
    low = text.lower()
    if not re.search(r"\brectangle\b", low):
        return False
    has_length = bool(re.search(r"\b(length| लंबाई)\b", low))
    has_breadth = bool(re.search(r"\b(breadth|width| चौड़ाई)\b", low))
    # A named dimension must also carry a value; merely mentioning it is not enough.
    length_value = bool(re.search(r"\b(length)\s*(?:of|=|:)?\s*[-+]?\d", low))
    breadth_value = bool(re.search(r"\b(breadth|width)\s*(?:of|=|:)?\s*[-+]?\d", low))
    if length_value and breadth_value:
        return False
    if not has_length and not has_breadth:
        return True
    return not (length_value and breadth_value)


def analyze_question(text, *, source="text", ocr_confidence=None,
                     history_available=False) -> dict:
    """Return a structured, JSON-safe reading of a student question.

    Legacy fields are included alongside DQI fields so existing callers remain
    compatible. History is used only to resolve explicit contextual references.
    """
    raw = text if isinstance(text, str) else ""
    if len(raw) > MAX_INPUT_CHARS:
        raw = raw[:MAX_INPUT_CHARS]
    clean = _normalise_surface(raw)
    low = clean.lower()
    intent, score = "unknown", 0.0
    for candidate, pattern in _INTENT_PATTERNS:
        if re.search(pattern, low, re.I):
            intent, score = candidate, 0.94
            break
    if intent == "unknown" and re.search(r"\b(find|calculate|compute|determine)\b", low):
        intent, score = "solve", 0.82

    pieces = _split_questions(clean)
    conditions = []
    for line in re.split(r"[\n;]+", clean):
        if any(marker in line.lower() for marker in _CONDITION_MARKERS):
            conditions.append(line.strip())

    codes, notes = [], []
    for pattern, code, note in _AMBIGUOUS_MARKERS:
        if pattern.search(clean):
            codes.append(code)
            notes.append(note)

    confidence = None
    try:
        if ocr_confidence is not None:
            confidence = max(0.0, min(100.0, float(ocr_confidence)))
    except (TypeError, ValueError):
        confidence = None
    if confidence is not None and confidence < 60:
        codes.append("low_ocr_confidence")
        notes.append("The source reading has low OCR confidence; verify it before solving.")

    missing_information = []
    rectangle_missing = _missing_rectangle_dimensions(clean)
    if rectangle_missing:
        missing_information.extend(["length", "breadth"])
        codes.append("missing_rectangle_dimensions")
        notes.append("Rectangle area requires both length and breadth.")
    contextual_reference = bool(_CONTEXT_REFERENCE.search(clean))
    if contextual_reference and not history_available:
        missing_information.append("referenced_context")
        codes.append("missing_referenced_context")
        notes.append("The question refers to context that is not available.")

    needs = bool(codes)
    reason = notes[0] if notes else None
    numbers = _NUMBER.findall(clean)
    quantities = [q.strip() for q in _QUANTITY.findall(clean) if q.strip()]
    # Preserve the bare fractional value as well as its unit-bearing quantity.
    # Older callers/tests consume the fraction token independently.
    for fraction in re.findall(r"(?<![\\w])\\d+\\s*/\\s*\\d+(?![\\w])", clean):
        if fraction not in quantities:
            quantities.append(fraction)
    result = QuestionAnalysis(
        original_text=raw,
        normalized_text=clean,
        language_hint=_language_hint(clean),
        source=str(source or "text"),
        ocr_confidence=confidence,
        intent=intent,
        intent_confidence=score,
        question_count=max(1, len(pieces)) if clean else 0,
        subquestions=pieces,
        numbers=numbers,
        conditions=conditions,
        ambiguity_codes=codes,
        ambiguity_notes=notes,
        needs_clarification=needs,
        clarification_reason=reason,
        safe_to_route=not needs,
    ).to_dict()

    # Backward-compatible response contract consumed by older callers.
    result.update({
        "action": _legacy_action(clean, intent),
        "quantities": quantities,
        "requested_outputs": _requested_outputs(clean),
        "missing_information": missing_information,
    })
    return result


def clarification_question(analysis: dict) -> str:
    """Return a concise, deterministic clarification for known missing inputs."""
    missing = set((analysis or {}).get("missing_information") or [])
    if {"length", "breadth"}.issubset(missing):
        return "Please provide the rectangle's length and breadth."
    if "referenced_context" in missing:
        return "Please share the question or context you want me to explain."
    reason = (analysis or {}).get("clarification_reason")
    if reason:
        return "Please clarify the incomplete or unclear part of the question."
    return ""


def _normalise_transcription(text: str) -> str:
    if not isinstance(text, str):
        return ""
    value = _normalise_surface(text).lower()
    value = re.sub(r"\s+", "", value)
    return value


def compare_transcriptions(first: str, second: str) -> dict:
    """Compare two OCR/transcription readings without silently choosing one."""
    left = _normalise_transcription(first)
    right = _normalise_transcription(second)
    agreement = left == right
    return {
        "agreement": agreement,
        "needs_student_confirmation": not agreement,
        "first_normalized": left,
        "second_normalized": right,
    }


__all__ = [
    "QuestionAnalysis", "analyze_question", "MAX_INPUT_CHARS",
    "clarification_question", "compare_transcriptions",
]
