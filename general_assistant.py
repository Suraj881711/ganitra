"""General-purpose AI routing for questions outside Ganitra's maths core.

The existing AI legs already have a general prompt and a verification gate.
This module exposes that path to private chat without weakening the maths
solver: maths-shaped asks stay on the maths-first pipeline, while genuine
non-maths / personal / science / coding asks may use the verified general
AI chain. Only the current user message is sent to the provider; chat history,
account profile, and group content are deliberately not attached here.
"""
import re


_MATHS_INTENT = re.compile(
    r"\b(?:maths?|mathematics|algebra|geometry|trigonometry|calculus|"
    r"arithmetic|equation|inequality|polynomial|derivative|integral|"
    r"probability|statistics|mensuration|factor(?:ise|ize)?|simplif(?:y|ication)|"
    r"differentiate|integrate|"
    r"hcf|lcm|gcd|prime number|quadratic|vector|matrix)\b"
    r"|गणित|बीजगणित|ज्यामिति|त्रिकोणमिति|अवकलन|समाकलन|समीकरण|गुणनखंड|"
    r"सरलीकरण|हल कीजिए|मान ज्ञात",
    re.IGNORECASE,
)
_MATHS_SHAPE = re.compile(
    r"(?:\d\s*[+*/=^<>≤≥%−×÷]\s*\d|\b\d+\s*(?:%|平方)|"
    r"[√∛∫∑π]|\\(?:frac|sqrt|int|sum)\b)"
)
_GENERAL_INTENT = re.compile(
    r"\b(?:what|why|how|who|where|when|which|explain|describe|"
    r"tell|write|draft|create|make|summari[sz]e|translate|"
    r"solve|calculate|compute|"
    r"help|can|could|would|should|is|are|do|does|did|"
    r"meaning|define|compare|suggest|recommend|teach|"
    r"kya|kaise|kyun|batao|samjhao|likho|madad|"
    r"mujhe|main|mai|mera|meri|mere|hum|ham)\b|[?？]",
    re.IGNORECASE,
)
_PERSONAL_SIGNAL = re.compile(
    r"\b(?:i feel|i am|i'm|my family|my friend|my parents|"
    r"my life|my problem|i need|i want|i cannot|i can't|"
    r"i am worried|i'm worried|i am scared|i'm scared|"
    r"mujhe|main pareshan|mai pareshan|mere saath|"
    r"meri problem|mera problem)\b",
    re.IGNORECASE,
)
_NON_GENERAL_KINDS = {
    "greeting", "companion", "saathi", "guidance", "practice",
    "followup", "wrong_question", "answer",
}


def should_use_general_ai(question, result):
    """Return True only for a meaningful non-maths fallback.

    Native maths answers and maths-shaped failures are never handed to the
    general model as a substitute for the specialist solver.
    """
    from external_ai import external_ai_enabled
    if not external_ai_enabled():
        return False
    if not isinstance(result, dict):
        return False
    kind = str(result.get("fallback_kind") or result.get("op") or "")
    if kind in _NON_GENERAL_KINDS:
        return False
    if kind not in {"nonmaths", "science", "not_found", "unverified"}:
        return False
    text = str(question or "").strip()
    if len(text) < 5 or _MATHS_INTENT.search(text) or _MATHS_SHAPE.search(text):
        return False
    # A clarification sentinel for one/two-word noise should not trigger a
    # costly general-model call. Personal statements are intentionally allowed.
    words = re.findall(r"[A-Za-z\u0900-\u097F]{2,}", text)
    if len(words) < 2:
        return False
    # Avoid sending random keyboard noise to a provider while still
    # allowing a personal statement without a question mark.
    return bool(_GENERAL_INTENT.search(text)
                or _PERSONAL_SIGNAL.search(text))


def answer_general_question(question, result, lang=None,
                            lang_request=None, student_class=None):
    """Try the configured, verified AI legs for a genuine general question.

    A provider outage, malformed response, rejected answer, or empty answer
    returns None; the caller then keeps the original honest fallback result.
    """
    from external_ai import external_ai_enabled
    if not external_ai_enabled():
        return None
    if not should_use_general_ai(question, result):
        return None
    try:
        from fallback import _looks_hindi, _verified_ai_answer
        hindi = (_looks_hindi(question) or lang in ("hi", "hinglish"))
        candidate = _verified_ai_answer(
            str(question).strip(), hindi, lang_request,
            general=True, student_class=student_class)
    except Exception:
        return None
    if not isinstance(candidate, dict):
        return None
    answer = candidate.get("answer")
    if not isinstance(answer, str) or not answer.strip():
        return None
    if candidate.get("plain") or candidate.get("fallback_kind") in {
            "not_found", "unverified", "wrong_question"}:
        return None
    shaped = dict(candidate)
    shaped["answer"] = answer.strip()
    shaped["op"] = "general_ai"
    shaped["fallback_kind"] = "general_ai"
    shaped["general_ai"] = True
    shaped["ai_generated"] = True
    # Keep the verification metadata from the shared AI gate intact. This
    # flag means the configured verifier accepted the candidate; it does
    # not claim that every possible factual claim is independently proven.
    return shaped
