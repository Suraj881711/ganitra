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
    (r"\b(?:with steps|show steps?|step by step|show working|full solution)\b|"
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


def _split_subquestions(source: str) -> list[str]:
    """Split only clearly labelled, line-separated sub-questions.

    Avoid splitting ordinary numbered values or comma-separated equations.
    The original source_text remains untouched for downstream solvers.
    """
    marker = re.compile(
        r"(?im)^\s*(?:(?:question|ques|q)\s*)?(?:"
        r"\(?[a-h]\)|[1-9][0-9]*[.)])\s+"
    )
    # Some clients and prompt fixtures serialize line breaks as the
    # two-character escape "\\n". Treat those exactly like real line
    # boundaries for parsing, while leaving the original question text
    # untouched in the returned evidence.
    parse_source = (source.replace("\\r\\n", "\n")
                    .replace("\\n", "\n").replace("\\r", "\n"))
    matches = list(marker.finditer(parse_source))
    if len(matches) < 2:
        return []
    parts = []
    for index, match in enumerate(matches):
        end = (matches[index + 1].start()
               if index + 1 < len(matches) else len(parse_source))
        part = parse_source[match.end():end].strip()
        if part:
            parts.append(part)
    return parts if len(parts) >= 2 else []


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
        if (re.search(r"[0-9+−×÷*/=<>^√-]", left + right)
                or _matches(r"\b(?:solve|find|value of|for)\s*$",
                            source[max(0, match.start() - 18):match.start()])):
            variable_hits.append(match.group(0).lower())
    variables = _unique(variable_hits)
    conditions = _unique([
        m.group(0) for pattern in _CONDITION_PATTERNS
        for m in re.finditer(pattern, source, re.IGNORECASE)
    ])
    requested_outputs = [name for pattern, name in _OUTPUT_PATTERNS
                         if _matches(pattern, source)]
    if (re.search(r"\\bshow\\s+(?:the\\s+)?steps?\\b", source, re.I)
            and "steps" not in requested_outputs):
        requested_outputs.append("steps")
    subquestions = _split_subquestions(original[:_MAX_TEXT])

    missing: list[str] = []
    # MCQ options may mention a shape or operation in a distractor; those
    # words are not evidence that the student is asking to calculate it.
    has_mcq_options = len(re.findall(r"\([A-D]\)", source, re.I)) >= 2
    # Only ask when the wording explicitly requests a calculation but omits
    # data that the named operation cannot proceed without. "Find the
    # equation of a line" is a construction task, not a request to supply
    # an equation; "solve the equation" is the latter.
    if not has_mcq_options:
        if (_matches(
                r"\b(?:solve|find the value of|value of|nikalo|nikaalo|"
                r"gyat karo)\s+[a-z]\b|"
                r"\b[a-z]\s+(?:ki|ka)\s+(?:value|maan)\s+"
                r"(?:nikalo|nikaalo|batao|gyat karo)\b|"
                r"\b[a-z]\s+(?:का|की)\s+(?:मान|value)\s+"
                r"(?:निकालो|बताओ|ज्ञात करो)", lowered)
                and not operators and not quantities):
            missing.append("equation_or_expression")
        if (_matches(r"\bsolve\s+(?:the\s+)?equation\b", lowered)
                or (_matches(r"\bsolve\b", lowered) and variables)):
            if not re.search(r"(?:<=|>=|≤|≥|=|<|>)", source) and not history_available:
                missing.append("equation")
        rectangle_request = _matches(
            r"\b(?:area|kshetrafal)\s+of\s+(?:a\s+)?rectangle\b|"
            r"\brectangle\s+(?:ka|ki)\s+(?:area|kshetrafal)\b|"
            r"\baayat\s+ka\s+(?:area|kshetrafal)\b|"
            r"आयत\s+का\s+(?:क्षेत्रफल|एरिया)", lowered)
        if rectangle_request and len(quantities) < 2:
            missing.append("rectangle_dimensions")
        circle_request = _matches(
            r"\b(?:area|kshetrafal)\s+of\s+(?:a\s+)?circle\b|"
            r"\bcircle\s+(?:ka|ki)\s+(?:area|kshetrafal)\b|"
            r"\b(?:circle|vritt)\s+ka\s+(?:area|kshetrafal)\b|"
            r"वृत्त\s+का\s+(?:क्षेत्रफल|एरिया)", lowered)
        if circle_request and not quantities:
            missing.append("circle_radius_or_diameter")
    if _matches(
            r"\b(?:which|what)\s+(?:is\s+)?(?:bigger|greater|smaller|larger)\b|"
            r"\b(?:kaun|kon)\s+(?:bada|badi|chhota|chhoti)\s+hai\b|"
            r"\bcompare\s+(?:these|dono|them)\b", lowered):
        if len(quantities) < 2:
            missing.append("comparison_values")
    # "that" is also a grammatical complementiser ("probability that
    # both coins show heads"), not necessarily a reference to prior chat.
    # Only treat it as contextual when it explicitly points to a noun.
    has_context_reference = (
        _matches(r"\b(?:this|it|same|iska|uska|ye|woh)\b", lowered)
        or _matches(r"\bthat\s+(?:one|question|step|method|answer)\b",
                    lowered))
    if has_context_reference and not history_available:
        # A pronoun alone is not enough: require an otherwise elliptical ask.
        if len(source.split()) <= 7 and not quantities and not operators:
            missing.append("referenced_context")

    unique_missing = _unique(missing)
    action = actions[0] if actions else "unspecified"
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
        "subquestions": subquestions,
        "is_multi_part": len(subquestions) > 1,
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
    roman = language.lower() in {"hinglish", "roman"}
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
    locale_prompts = {
        "hi": {
            "equation_or_expression": "कृपया हल करने के लिए पूरा समीकरण या व्यंजक भेजें।",
            "equation": "कृपया दोनों पक्षों सहित पूरा समीकरण भेजें।",
            "rectangle_dimensions": "आयत की लंबाई और चौड़ाई बताइए।",
            "circle_radius_or_diameter": "वृत्त की त्रिज्या या व्यास बताइए।",
            "comparison_values": "किन दो मानों या वस्तुओं की तुलना करनी है?",
            "referenced_context": "आप पिछले किस प्रश्न या चरण की बात कर रहे हैं?",
        },
        "mr": {
            "equation_or_expression": "कृपया सोडवायचे संपूर्ण समीकरण किंवा व्यंजक पाठवा.",
            "equation": "कृपया दोन्ही बाजूंसह संपूर्ण समीकरण पाठवा.",
            "rectangle_dimensions": "आयताची लांबी आणि रुंदी किती आहे?",
            "circle_radius_or_diameter": "वर्तुळाची त्रिज्या किंवा व्यास किती आहे?",
            "comparison_values": "कोणत्या दोन मूल्यांची किंवा वस्तूंची तुलना करायची आहे?",
            "referenced_context": "तुम्ही मागील कोणत्या प्रश्नाबद्दल किंवा पायरीबद्दल बोलत आहात?",
        },
        "bn": {
            "equation_or_expression": "যে চলকের মান বের করতে হবে, তার সম্পূর্ণ সমীকরণ বা রাশি দিন।",
            "equation": "দুই পাশসহ সম্পূর্ণ সমীকরণটি দিন।",
            "rectangle_dimensions": "আয়তক্ষেত্রটির দৈর্ঘ্য ও প্রস্থ কত?",
            "circle_radius_or_diameter": "বৃত্তটির ব্যাসার্ধ বা ব্যাস কত?",
            "comparison_values": "কোন দুটি মান বা বস্তুর তুলনা করতে হবে?",
            "referenced_context": "আপনি আগের কোন প্রশ্ন বা ধাপটির কথা বলছেন?",
        },
        "ta": {
            "equation_or_expression": "தீர்க்க வேண்டிய முழு சமன்பாடு அல்லது கோவையைப் பகிரவும்.",
            "equation": "இரு பக்கங்களும் உள்ள முழு சமன்பாட்டைப் பகிரவும்.",
            "rectangle_dimensions": "செவ்வகத்தின் நீளம் மற்றும் அகலம் என்ன?",
            "circle_radius_or_diameter": "வட்டத்தின் ஆரம் அல்லது விட்டம் என்ன?",
            "comparison_values": "எந்த இரண்டு மதிப்புகள் அல்லது பொருட்களை ஒப்பிட வேண்டும்?",
            "referenced_context": "முந்தைய எந்தக் கேள்வி அல்லது படியைக் குறிப்பிடுகிறீர்கள்?",
        },
        "te": {
            "equation_or_expression": "పరిష్కరించాల్సిన పూర్తి సమీకరణం లేదా వ్యక్తీకరణను పంపండి.",
            "equation": "రెండు వైపులతో కూడిన పూర్తి సమీకరణాన్ని పంపండి.",
            "rectangle_dimensions": "దీర్ఘచతురస్రం పొడవు, వెడల్పు ఎంత?",
            "circle_radius_or_diameter": "వృత్తం వ్యాసార్థం లేదా వ్యాసం ఎంత?",
            "comparison_values": "ఏ రెండు విలువలు లేదా వస్తువులను పోల్చాలి?",
            "referenced_context": "మీరు మునుపటి ఏ ప్రశ్న లేదా దశను సూచిస్తున్నారు?",
        },
    }
    if language.lower() in locale_prompts:
        return locale_prompts[language.lower()].get(key)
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
