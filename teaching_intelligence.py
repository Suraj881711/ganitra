"""Shared, class-aware teaching guidance for every AI fallback leg.

This module shapes explanations only; it never changes a solver result,
calculation, verification status, or claimed mathematical answer.
"""
from __future__ import annotations

import re


def class_instruction(student_class):
    """Return a bounded, age-appropriate teaching directive or empty string."""
    try:
        grade = int(str(student_class).strip())
    except (TypeError, ValueError):
        return ""
    if not 1 <= grade <= 12:
        return ""
    if grade <= 5:
        level = (
            "Use concrete familiar objects (toffees, pencils, fingers, "
            "shapes), very short sentences and one tiny step at a time. "
            "Show what the operation means before using symbols. Avoid "
            "algebraic notation unless the student already used it."
        )
    elif grade <= 8:
        level = (
            "Explain the idea in plain language first, then show the "
            "school method and each calculation. Define any new term "
            "briefly and connect it to one familiar example when useful."
        )
    elif grade <= 10:
        level = (
            "Use the appropriate NCERT/board method: state the relevant "
            "rule or formula, explain why it applies, substitute values, "
            "show algebraic steps and finish with a clear conclusion."
        )
    else:
        level = (
            "Use mathematically precise, age-appropriate senior-secondary "
            "reasoning. State assumptions and conditions, justify each "
            "transformation, and include domain restrictions or proof "
            "details where they matter. Do not oversimplify."
        )
    return f"Student level: Class {grade}. {level}"


def classify_mistake(student_work, expected_work=None):
    """Conservative label for explicit student work; unknown is preferable to guessing."""
    work = str(student_work or "").strip()
    if not work:
        return "unknown"
    text = work.lower()
    conceptual = (
        r"\b(?:used? the wrong formula|wrong formula|wrong rule|"
        r"mixed up|confused|because .* means|assumed that|"
        r"multiplied instead of|divided instead of)\b"
    )
    if re.search(conceptual, text):
        return "conceptual"
    if expected_work:
        # Only label a likely arithmetic slip when the student's
        # intermediate expression matches the expected expression
        # but its stated evaluated value differs.
        expected = str(expected_work).lower()
        lhs = re.findall(r"([^=\n]+)=\s*([-+]?\d+(?:\.\d+)?)", text)
        rhs = re.findall(r"([^=\n]+)=\s*([-+]?\d+(?:\.\d+)?)", expected)
        for expr, value in lhs:
            for exp_expr, exp_value in rhs:
                norm = lambda s: re.sub(r"\s+", "", s)
                if norm(expr) == norm(exp_expr) and value != exp_value:
                    return "calculation"
    return "unknown"


def teaching_instruction(student_class=None, question=None,
                         previous_explanations=None):
    """Build a safe tutoring policy; prior explanations are treated as untrusted context."""
    rules = [
        "TEACHING MODE (apply without changing the verified maths):",
        "- Teach the concept, not only the final answer. Explain why each important step is valid.",
        "- If the student shares working, find the FIRST step that goes wrong. Explain only that point first; do not restart the whole solution unless asked.",
        "- Distinguish an arithmetic/calculation slip from a conceptual misunderstanding. Name the type only when the supplied working supports it; otherwise say what is unclear and ask one focused question.",
        "- Give one small, relevant everyday example only when it makes the idea clearer; never invent numbers that could be confused with the student's question.",
        "- Do not repeat an earlier explanation word-for-word. If prior explanation context is available, use a different representation or analogy and build on what was already explained.",
        "- Match vocabulary, notation, sentence length and depth to the student's class. Never talk down to senior students.",
        "- Avoid unnecessary repetition: explain each idea once, then check understanding with one short, targeted question only when useful.",
        "- Preserve every number and condition in the question. Teaching language must never override solver output or verification.",
    ]
    level = class_instruction(student_class)
    if level:
        rules.append(level)
    q = str(question or "").strip()
    if q and re.search(r"\b(?:step\s*\d+|first step|last step|this step|ye step|is step)\b", q, re.I):
        rules.append("The student has pointed to a particular step: focus on that step and its immediate reason.")
    if previous_explanations:
        rules.append("Earlier explanation context is supplied: do not reproduce it; explain the missing idea in a fresh way.")
    return "\n".join(rules)


__all__ = ["class_instruction", "classify_mistake", "teaching_instruction"]
