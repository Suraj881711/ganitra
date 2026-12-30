import re
from typing import List, Dict, Optional, Any

__all__ = [
    "is_practice_request",
    "extract_qref",
    "find_question_in_paper",
    "brain_answer",
    "clean_answer_text",
]

# ----------------------------------------------------------------------
# Helper utilities (internal, never raise)
# ----------------------------------------------------------------------
def _safe_lower(text: str) -> str:
    try:
        return text.lower()
    except Exception:
        return ""

def _first_non_none(*items):
    for i in items:
        if i is not None:
            return i
    return None

# ----------------------------------------------------------------------
# Public API
# ----------------------------------------------------------------------
def is_practice_request(text: str) -> bool:
    """
    Detect if the user is asking for practice questions rather than a
    specific problem to solve.
    """
    try:
        txt = _safe_lower(text)
        # Keywords in English, Hindi and Hinglish
        practice_keywords = [
            r"\bpractice\b",
            r"\bquestions?\b",
            r"\bqustion\b",
            r"\bqustin\b",
            r"\bsawal\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karane ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bsolve karne ke liye\b",
            r"\bgive me some questions\b",
            r"\bquestions? do\b",
            r"\bquestions? chahiye\b",
            r"\bquestions? milenge\b",
            r"\bquestions? chahiye\b",
            r"\bquestions? chahiye\b",
            r"\bquestions? chahiye\b",
            r"\bquestions? chahiye\b",
        ]
        pattern = re.compile("|".join(practice_keywords), re.IGNORECASE)
        return bool(pattern.search(txt))
    except Exception:
        return False


def extract_qref(text: str) -> Optional[int]:
    """
    Extract a question number reference from the text.
    Returns the integer number or None.
    """
    try:
        txt = _safe_lower(text)
        # Examples: "Q22", "question 5", "22 wala sawal", "no. 12"
        regex = re.compile(
            r"(?:\bq(?:uestion)?\b|(?:\bno\.?\b)|\bwala\b|\bnumber\b)?\s*#?\s*(\d+)",
            re.IGNORECASE,
        )
        match = regex.search(txt)
        if match:
            return int(match.group(1))
        return None
    except Exception:
        return None


def find_question_in_paper(paper_text: str, n: int) -> Optional[str]:
    """
    Given a full exam paper as a string and a question number n,
    return the full text of that question (including any OR alternatives)
    or None if not found.
    """
    try:
        # Normalise line endings
        txt = paper_text.replace("\r\n", "\n").replace("\r", "\n")
        # Build a pattern that matches the start of question n
        start_pat = re.compile(
            rf"(^|[\s\n])(?:Q\s*)?{n}\s*[\.\)]\s+", re.IGNORECASE
        )
        start_match = start_pat.search(txt)
        if not start_match:
            return None

        start_idx = start_match.end()
        # Find the start of the next question (any number)
        next_pat = re.compile(r"(?:^|[\s\n])Q\s*\d+\s*[\.\)]\s+|\n\s*\d+\s*[\.\)]\s+", re.IGNORECASE)
        next_match = next_pat.search(txt, start_idx)
        end_idx = next_match.start() if next_match else len(txt)

        question_body = txt[start_idx:end_idx].strip()
        return question_body if question_body else None
    except Exception:
        return None


def brain_answer(
    question: str,
    history: Optional[List[Dict[str, Any]]] = None,
    lang: Optional[str] = None,
    student_class=None,
    verify_question: Optional[str] = None,
    mode: str = "solve",
) -> Optional[Dict[str, Any]]:
    """AI legs behind the SAME verification gate as the main
    chain (Wave 351, audit P0-1: this path used to return the
    first leg's unchecked answer — multi-question, practice,
    paper Q-ref and terminal fallback all bypassed
    aiverify.verify_chain). A valued answer now needs its
    deterministic pass or a cross-leg consensus, and every
    candidate's numeric steps must balance; unverifiable
    returns None so the caller falls through honestly.
    `mode="practice"` generates questions (not an answer
    claim): sanity + step balance still apply, and any
    stated Q/Ans pair that a deterministic check can judge
    must pass. History: last 8 turns, oldest first."""
    # Practice, multi-question and paper-context generation used to call
    # external provider legs. Native solver only in application runtime.
    from external_ai import external_ai_enabled
    if not external_ai_enabled():
        return None

    try:
        prompt_parts = []
        if history:
            for turn in reversed(list(history)[:8]):
                q = turn.get("question", "")
                a = (turn.get("result") or {}).get("answer", "") or turn.get("answer", "")
                if q:
                    prompt_parts.append(f"Student: {q}\nTutor: {a}")
        cls = ""
        try:
            c = int(str(student_class).strip())
            cls = f" The student is in Class {c}; teach at Class {c} level."
        except Exception:
            pass
        if mode == "general":
            instruction = (
                "Instruction: You are Ganitra, a friendly general-purpose "
                "AI assistant with special strength in Maths and learning. "
                "Answer the user's actual question across everyday life, "
                "science, technology, coding, careers, writing, and general "
                "knowledge. Be clear, useful, respectful, and appropriately "
                "detailed. Use the student's language and script. Do not "
                "invent facts, sources, personal details, or certainty. "
                "Separate established facts from opinions or suggestions; "
                "state uncertainty when needed and ask one focused question "
                "only when essential information is missing. For medical, "
                "legal, financial, or safety-critical matters, give general "
                "information, avoid pretending to be a professional, and "
                "encourage qualified help for consequential decisions. "
                "Never claim to have performed an action you did not perform."
                + cls)
        else:
            instruction = (
                "Instruction: Understand the student intent (solve, "
                "practice questions, follow-up, concept). Answer in the "
                "student's own language and script, short and teacher-like, "
                "maths correct. Never say Answer not found or Samajh nahi "
                "aaya; if truly incomplete, say exactly what is missing. "
                "Finish a solved question with exactly one last line: "
                "Answer: <final answer>." + cls)
        prompt_parts.append(instruction)
        prompt_parts.append(f"Student: {question}")
        prompt = "\n".join(prompt_parts)
        banned = ["answer not found", "samajh nahi aaya",
                  "उत्तर नहीं मिला"]

        def _leg(module_name, func_name):
            def call():
                try:
                    mod = __import__(module_name,
                                     fromlist=[func_name])
                    kw = {}
                    # Keep the established maths prompt byte-for-byte for
                    # the default solve/practice modes. Only an explicit
                    # general-mode request may switch provider prompting.
                    if mode == "general":
                        kw["general"] = True
                    if student_class is not None:
                        kw["student_class"] = student_class
                    result = getattr(mod, func_name)(
                        prompt, lang=lang, detail=False, **kw)
                except Exception:
                    return None
                if not isinstance(result, dict) \
                        or not result.get("answer"):
                    return None
                if any(b in _safe_lower(result["answer"])
                       for b in banned):
                    return None
                result = dict(result)
                result["answer"] = clean_answer_text(
                    result["answer"])
                return result
            return call

        legs = [("groq", _leg("groq_fallback",
                               "try_groq_answer")),
                ("gemini", _leg("gemini_fallback",
                                 "try_gemini_answer")),
                ("openrouter",
                 _leg("openrouter_fallback",
                      "try_openrouter_answer"))]
        vq = verify_question or question
        if mode == "practice":
            from aiverify import sanity_check, step_check, \
                deterministic_check
            for _name, call in legs:
                result = call()
                if result is None:
                    continue
                ok, _ = sanity_check(vq, result)
                if not ok or not step_check(result)[0]:
                    continue
                # Judge any stated answer pairs we can parse:
                # a provably wrong stated answer rejects the set.
                bad = False
                for line in str(result["answer"]).splitlines():
                    if "ans" in line.lower() and "=" in line:
                        verdict, _c = deterministic_check(
                            line, {"answer": line})
                        if verdict == "fail":
                            bad = True
                            break
                if not bad:
                    result["ai_verification"] = "practice_sanity"
                    return result
            return None
        from aiverify import verify_chain
        return verify_chain(vq, legs, lang=lang,
                            student_class=student_class)
    except Exception:
        return None


def clean_answer_text(text: str) -> str:
    """
    Clean stray arrow glyphs, fix atan notation, collapse excessive blank lines.
    """
    try:
        # Remove arrow glyphs
        cleaned = re.sub(r"[↩↪⤴⤵]", "", text)

        # Fix atan patterns: atan (y) or atan(y) -> tan⁻¹y
        def _atan_repl(m):
            inner = m.group(1).strip()
            return f"tan⁻¹{inner}"

        cleaned = re.sub(r"atan\s*\(\s*([^\)]+)\s*\)", _atan_repl, cleaned, flags=re.IGNORECASE)

        # Collapse 3 or more consecutive blank lines into two
        cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)

        # Strip leading/trailing whitespace
        return cleaned.strip()
    except Exception:
        return text.strip() if isinstance(text, str) else ""
