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
) -> Optional[Dict[str, Any]]:
    """
    Generate an answer using the AI legs. Returns a dict like
    {"kind": str, "answer": str, "steps": [str]} or None.
    """
    try:
        # Build prompt (not sent to any model here, just for context)
        prompt_parts = []
        if history:
            for turn in history[:3]:  # newest first, up to 3
                q = turn.get("question", "")
                a = (turn.get("result") or {}).get("answer", "") or turn.get("answer", "")
                prompt_parts.append(f"Student: {q}\nTutor: {a}")

        prompt_parts.append("Instruction: Understand the student intent (solve, practice questions, follow-up, concept). Answer in the student's own language and script, short and teacher-like, maths correct. Never say Answer not found or Samajh nahi aaya; if truly incomplete, say exactly what is missing.")
        prompt_parts.append(f"Student: {question}")
        prompt = "\n".join(prompt_parts)

        # Helper to call a leg safely
        def _call_leg(module_name: str, func_name: str) -> Optional[Dict[str, Any]]:
            try:
                mod = __import__(module_name, fromlist=[func_name])
                func = getattr(mod, func_name)
                return func(prompt, lang=lang, detail=False, general=True)
            except Exception:
                return None

        # Try legs in order
        for mod_name, func_name in [
            ("groq_fallback", "try_groq_answer"),
            ("gemini_fallback", "try_gemini_answer"),
            ("openrouter_fallback", "try_openrouter_answer"),
        ]:
            result = _call_leg(mod_name, func_name)
            if not result:
                continue
            answer_text = result.get("answer", "")
            banned = [
                "answer not found",
                "samajh nahi aaya",
                "उत्तर नहीं मिला",
            ]
            if any(b.lower() in _safe_lower(answer_text) for b in banned):
                continue
            # Clean answer before returning
            result["answer"] = clean_answer_text(answer_text)
            return result
        return None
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
