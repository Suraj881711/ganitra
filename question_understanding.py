"""Conservative, structured understanding for student maths questions.

This layer extracts evidence; it never rewrites a student's values or claims
that OCR/vision text is correct. Uncertain or incomplete asks are surfaced to
the caller so the tutor can request one focused clarification.
"""
from __future__ import annotations

import re
from typing import Any

_MAX_TEXT = 8000

_NUMBER = re.compile(
    r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?(?:\s*/\s*\d+)?"
    r"(?:\s*(?:cm|mm|km|m|kg|g|ml|l|litres?|liters?|°|degrees?|"
    r"rupees?|rs\.?|hours?|minutes?|seconds?|days?|years?|%))?",
    re.IGNORECASE,
)
_VARIABLE = re.compile(r"(?<![A-Za-z])[a-z](?![A-Za-z])", re.IGNORECASE)
_OPERATORS = re.compile(r"<=|>=|!=|==|[+−\-×÷*/=<>^√∫∑∏%]")
_CONDITION_PATTERNS = (
    r"\b(?:at least|at most|no more than|no less than|not more than|"
    r"not less than|exactly|only|each|every|remaining|left over|"
    r"increased by|decreased by|greater than|less than|equal to|"
    r"if|when|where|given|assuming|such that|per|respectively)\b",
    r"\b(?:kam se kam|adhiktam|zyada se zyada|se adhik|se kam|"
    r"barabar|pratyek|har ek|bacha hua|shesh|agar|jab|diya hai|"
    r"maan lo|ke anusar)\b",
    r"(कम से कम|अधिकतम|अधिक से अधिक|से कम|से अधिक|बराबर|प्रत्येक|"
    r"शेष|बचा हुआ|यदि|जब|दिया गया|मान लीजिए)",
)
_ACTIONS = (
    (r"\b(?:solve|find|calculate|compute|evaluate|simplify|determine|"
     r"work out|nikalo|gyat karo|hal karo|batao)\b|"
     r"(हल करो|हल कीजिए|निकालो|ज्ञात करो|गणना करो)", "solve"),
    (r"\b(?:explain|teach|samjhao|samjha do|meaning|define)\b|"
     r"(समझाओ|समझाइए|अर्थ|परिभाषा)", "explain"),
    (r"\b(?:prove|show that|justify|verify|check)\b|"
     r"(सिद्ध करो|जाँचो|सत्यापित)", "prove_or_check"),
    (r"\b(?:draw|plot|graph|sketch)\b|"
     r"(बनाओ|आलेख|ग्राफ)", "visualise"),
    (r"\b(?:compare|which is greater|which is smaller|arrange)\b|"
     r"(तुलना|बड़ा कौन|छोटा कौन|क्रम में)", "compare"),
)
_OUTPUT_PATTERNS = (
    (r"\b(?:with steps|step by step|show working|full solution)\b|"
     r"(चरणों में|स्टेप बाय स्टेप)", "steps"),
    (r"\b(?:only answer|just the answer|final answer)\b|"
     r"(केवल उत्तर|सिर्फ जवाब)", "final_only"),
    (r"\b(?:in simplest form|simplest form|exact value)\b|"
     r"(सरलतम रूप|सटीक मान)", "exact_or_simplified"),
    (r"\b(?:with units|unit)\b|(?:इकाई)", "units"),
    (r"\b(?:graph|plot|diagram)\b|(?:ग्राफ|चित्र)", "diagram"),
)


def _matches(pattern: str, text: str) -> bool:
    return bool(re.search(pattern, text, re.IGNORECASE))


def _unique(items: list[str]) -> list[str]:
    return list(dict.fromkeys(items))


def analyze_question(text: Any, *, history_available: bool = False) -> dict[str, Any]:
    """Return a deterministic evidence map and conservative clarification flags."""
    original = text if isinstance(text, str) else ""
    source = re.sub(r"\s+", " ", original).strip()[:_MAX_TEXT]
    lowered = source.lower()

    actions = [name for pattern, name in _ACTIONS if _matches(pattern, source)]
    quantities = [m.group(0).strip() for m in _NUMBER.finditer(source)]
    operators = _unique(_OPERATORS.findall(source))
    # A lone letter is a variable only in a mathematical neighbourhood,
    # not an article/pronoun/unit embedded in ordinary Hinglish prose.
    variable_hits = []
    for match in _VARIABLE.finditer(source):
        left = source[max(0, match.start() - 2):match.start()]
        right = source[match.end():match.end() + 2]
        if (re.search(r"[0-9+−\\-×÷*/=<>^√]", left + right)
                or _matches(r"\\b(?:solve|find|value of|for)\\s*$",
                            source[max(0, match.start() - 18):match.start()])):
            variable_hits.append(match.group(0).lower())
    variables = _unique(variable_hits)
    conditions = _unique([
        m.group(0) for pattern in _CONDITION_PATTERNS
        for m in re.finditer(pattern, source, re.IGNORECASE)
    ])
    requested_outputs = [name for pattern, name in _OUTPUT_PATTERNS
                         if _matches(pattern, source)]

    missing: list[str] = []
    # Only ask when the wording explicitly requests a calculation but omits
    # data that the named operation cannot proceed without.
    if _matches(r"\b(?:solve|find the value of|value of)\s+[a-z]\b", lowered) and not operators:
        missing.append("equation_or_expression")
    if _matches(r"\b(?:solve|find)\s+(?:the\s+)?equation\b", lowered) and not operators:
        missing.append("equation")
    if _matches(r"\b(?:area|kshetrafal)\s+of\s+(?:a\s+)?rectangle\b", lowered):
        if len(quantities) < 2:
            missing.append("rectangle_dimensions")
    if _matches(r"\b(?:area|kshetrafal)\s+of\s+(?:a\s+)?circle\b", lowered):
        if not _matches(r"\b(?:radius|diameter|trijya|vyas)\b", lowered) and not quantities:
            missing.append("circle_radius_or_diameter")
    if _matches(r"\b(?:which|what)\s+(?:is\s+)?(?:bigger|greater|smaller|larger)\b", lowered):
        if len(quantities) < 2:
            missing.append("comparison_values")
    if _matches(r"\b(?:this|that|it|same|iska|uska|ye|woh)\b", lowered) and not history_available:
        # A pronoun alone is not enough: require an otherwise elliptical ask.
        if len(source.split()) <= 7 and not quantities and not operators:
            missing.append("referenced_context")

    unique_missing = _unique(missing)
    action = actions[0] if len(actions) == 1 else (
        "multi_intent" if len(actions) > 1 else "unspecified"
    )
    # "Solve and explain" is a combined teaching request, not ambiguity.
    ambiguous = bool(unique_missing)
    return {
        "schema_version": 1,
        "source_text": source,
        "action": action,
        "actions_detected": actions,
        "quantities": quantities,
        "variables": variables,
        "operators": operators,
        "conditions": conditions,
        "requested_outputs": requested_outputs,
        "missing_information": unique_missing,
        "needs_clarification": ambiguous,
        "confidence": "low" if ambiguous else ("medium" if source else "none"),
    }


def clarification_question(analysis: dict[str, Any], *, language: str = "en") -> str | None:
    """Return one focused question; never fabricate missing source values."""
    missing = analysis.get("missing_information") or []
    key = missing[0] if missing else None
    if not key:
        return None
    roman = language.lower() in {"hi", "hinglish"}
    prompts = {
        "equation_or_expression": (
            "Please share the complete equation or expression you want me to solve."
            if not roman else
            "Jis variable ko solve karna hai, uski poori equation ya expression bhej do."
        ),
        "equation": (
            "Please share the complete equation, including both sides."
            if not roman else
            "Please poori equation bhejo, dono sides ke saath."
        ),
        "rectangle_dimensions": (
            "Please provide the rectangle's length and breadth."
            if not roman else
            "Rectangle ki length aur breadth kya hain?"
        ),
        "circle_radius_or_diameter": (
            "Please provide the circle's radius or diameter."
            if not roman else
            "Circle ka radius ya diameter kitna hai?"
        ),
        "comparison_values": (
            "Which two values or objects should I compare?"
            if not roman else
            "Kin do values ya cheezon ki comparison karni hai?"
        ),
        "referenced_context": (
            "Which earlier question or step are you referring to?"
            if not roman else
            "Aap kis pichhle question ya step ki baat kar rahe ho?"
        ),
    }
    return prompts.get(key)


def compare_transcriptions(first: str, second: str) -> dict[str, Any]:
    """Compare independent reads; uncertainty always blocks automatic solving.

    Missing inputs and comparison failures are NOT evidence of agreement.
    The caller must obtain a fresh read or student confirmation instead.
    """
    if not isinstance(first, str) or not first.strip():
        return {
            "agreement": False,
            "conflicts": [{"reason": "missing_first_transcription"}],
            "needs_student_confirmation": True,
        }
    if not isinstance(second, str) or not second.strip():
        return {
            "agreement": False,
            "conflicts": [{"reason": "missing_second_transcription"}],
            "needs_student_confirmation": True,
        }
    try:
        from question_reading import math_token_conflicts
        conflicts = math_token_conflicts(first, second)
    except Exception as exc:
        return {
            "agreement": False,
            "conflicts": [{"reason": "comparison_failed",
                           "error_type": type(exc).__name__}],
            "needs_student_confirmation": True,
        }
    return {
        "agreement": not bool(conflicts),
        "conflicts": conflicts,
        "needs_student_confirmation": bool(conflicts),
    }
