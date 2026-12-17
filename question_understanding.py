"""Deep Question Understanding (DQI) — conservative pre-solver analysis.

This module does not solve questions and never repairs mathematical
content. It builds an auditable representation of what the student
wrote, extracts explicit constraints, detects likely multi-question
input and identifies only high-confidence ambiguity that warrants a
clarification. Unknown phrasing is preserved, not guessed.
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
    # Split only on strong boundaries. A comma is deliberately not a boundary:
    # it commonly separates data in statistics and sequence questions.
    parts = [p.strip(" \n\t-") for p in _QUESTION_SPLIT.split(text)]
    return [p for p in parts if p]


def analyze_question(text, *, source="text", ocr_confidence=None) -> dict:
    """Return a structured, JSON-safe reading of a student question.

    source is descriptive metadata only (text/hinglish/image/pdf/handwriting).
    OCR confidence is accepted as 0..100; it is never fabricated.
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
    # Never ask a student to clarify merely because the intent is unknown.
    needs = bool(codes)
    reason = notes[0] if notes else None
    return QuestionAnalysis(
        original_text=raw,
        normalized_text=clean,
        language_hint=_language_hint(clean),
        source=str(source or "text"),
        ocr_confidence=confidence,
        intent=intent,
        intent_confidence=score,
        question_count=max(1, len(pieces)) if clean else 0,
        subquestions=pieces,
        numbers=_NUMBER.findall(clean),
        conditions=conditions,
        ambiguity_codes=codes,
        ambiguity_notes=notes,
        needs_clarification=needs,
        clarification_reason=reason,
        safe_to_route=not needs,
    ).to_dict()


__all__ = ["QuestionAnalysis", "analyze_question", "MAX_INPUT_CHARS"]
