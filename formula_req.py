"""Wave 374: the FORMULA-LIST intent (Suraj, 12 Dec 2026).

"diff ke formula list chahiye" used to fall through the
whole solver + AI chain and, on a slow server, ended at
the "Server is slow" line — for a list that never changes.
A formula list is verified static content: it is served
locally, instantly, in the student's own language flavour
(English / Hinglish-Roman / Hindi-Devanagari), and never
depends on an AI leg.

Scope (this wave): differentiation.  The matcher claims
only a formula-LIST ask about differentiation/derivatives
— a concrete problem ("differentiate x^2", "sin x ka
derivative batao") is never captured: the vetoes run
first, exactly like notes_req / practice_req.
"""

import re

_DIFF_WORDS = (
    "differentiation", "derivative", "derivatives", "diff",
    "avkalan", "avakalan", "अवकलन", "डिफरेंशिएशन",
    "डेरिवेटिव",
)
_FORMULA_WORDS = (
    "formula", "formulas", "formulae", "sutra", "सूत्र",
    "फॉर्मूला", "फार्मूला",
)
_LIST_WORDS = (
    "list", "sare", "saare", "sab", "all", "chahiye",
    "चाहिए", "do", "batao", "bata", "बताओ", "दो",
    "ke formula", "के सूत्र", "table", "chart",
)

_HEADS = {
    "en": "Differentiation — Formula List",
    "roman": "Differentiation — Formula List",
    "dev": "अवकलन (Differentiation) — सूत्र सूची",
}
_TAILS = {
    "en": "Send any differentiation question and I will "
          "solve it step by step with these formulas.",
    "roman": "Ab koi bhi differentiation ka sawal bhejo, "
             "inhi formulas se step by step solve karke "
             "dunga.",
    "dev": "अब कोई भी अवकलन का सवाल भेजो, इन्हीं सूत्रों "
           "से step by step हल करके दूँगा।",
}
_GROUP_HEADS = {
    "en": ("Basic formulas", "Trigonometric formulas",
           "Inverse trigonometric formulas",
           "Exponential and logarithmic formulas",
           "Rules of differentiation"),
    "roman": ("Basic formulas", "Trigonometry ke formulas",
              "Inverse trigonometry ke formulas",
              "Exponential aur logarithmic formulas",
              "Differentiation ke rules"),
    "dev": ("मूल सूत्र", "त्रिकोणमितीय सूत्र",
            "प्रतिलोम त्रिकोणमितीय सूत्र",
            "घातांकीय और लघुगणकीय सूत्र",
            "अवकलन के नियम"),
}

# Verified standard differentiation formulas.  Notation is
# plain unicode so every render path (chat, copy, voice)
# shows the same thing.
_GROUPS = (
    (
        "d/dx (c) = 0   (c = constant)",
        "d/dx (x) = 1",
        "d/dx (xⁿ) = n·xⁿ⁻¹",
        "d/dx (√x) = 1/(2√x)",
        "d/dx (1/x) = −1/x²",
        "d/dx (1/xⁿ) = −n/xⁿ⁺¹",
    ),
    (
        "d/dx (sin x) = cos x",
        "d/dx (cos x) = −sin x",
        "d/dx (tan x) = sec²x",
        "d/dx (cot x) = −cosec²x",
        "d/dx (sec x) = sec x · tan x",
        "d/dx (cosec x) = −cosec x · cot x",
    ),
    (
        "d/dx (sin⁻¹x) = 1/√(1−x²)",
        "d/dx (cos⁻¹x) = −1/√(1−x²)",
        "d/dx (tan⁻¹x) = 1/(1+x²)",
        "d/dx (cot⁻¹x) = −1/(1+x²)",
        "d/dx (sec⁻¹x) = 1/(|x|√(x²−1))",
        "d/dx (cosec⁻¹x) = −1/(|x|√(x²−1))",
    ),
    (
        "d/dx (eˣ) = eˣ",
        "d/dx (aˣ) = aˣ · log a",
        "d/dx (log x) = 1/x",
        "d/dx (logₐx) = 1/(x · log a)",
    ),
    (
        "Sum/Difference: d/dx (u ± v) = du/dx ± dv/dx",
        "Product: d/dx (u·v) = u·(dv/dx) + v·(du/dx)",
        "Quotient: d/dx (u/v) = "
        "[v·(du/dx) − u·(dv/dx)] / v²",
        "Chain: d/dx f(g(x)) = f′(g(x)) · g′(x)",
        "Constant multiple: d/dx (c·u) = c·(du/dx)",
    ),
)


def _has_word(text, words):
    for w in words:
        if w.isascii():
            if re.search(r"\b" + re.escape(w) + r"\b", text):
                return True
        elif w in text:
            return True
    return False


def parse_formula_request(text):
    """{"topic": "differentiation"} for a differentiation
    formula-list ask, else None."""
    raw = str(text or "")
    t = raw.lower()
    if not _has_word(t, _DIFF_WORDS):
        return None
    if not _has_word(t, _FORMULA_WORDS):
        return None
    # Vetoes: a concrete problem is never a list request.
    if "=" in t:
        return None
    if any(ch.isdigit() for ch in raw) and any(
            ch in t for ch in "+-*/^"):
        return None
    # A specific function named without a list ask is a
    # solve request ("sin x ke derivative ka formula"),
    # not a list request.
    specific = _has_word(t, ("sin", "cos", "tan", "cot",
                             "sec", "cosec", "log", "ln"))
    wants_list = _has_word(t, _LIST_WORDS) or "formulas" in t \
        or "formulae" in t or "सूत्रों" in t
    if specific and not wants_list:
        return None
    if not wants_list and "formula" not in t:
        return None
    return {"topic": "differentiation"}


def _flavour_of(text, lang_request=None):
    if lang_request == "hi":
        return "dev"
    if lang_request == "hinglish":
        return "roman"
    if lang_request == "en":
        return "en"
    try:
        from fallback import _flavour
        return _flavour(text)
    except Exception:
        return "en"


def differentiation_result(flavour="en"):
    if flavour not in _HEADS:
        flavour = "en"
    steps = []
    for head, group in zip(_GROUP_HEADS[flavour], _GROUPS):
        steps.append(head + ":")
        steps.extend(group)
    steps.append(_TAILS[flavour])
    return {"type": "Formula list", "op": "formula_req",
            "answer": _HEADS[flavour], "steps": steps,
            "fallback_kind": "formula_req"}


def handle_message(session, user_id, chat_id, text,
                   lang="en", lang_request=None,
                   student_class=None):
    """One chat message through the formula-list flow.
    Returns the api payload, or None when the message is
    not a formula-list request.  Purely local — no solver,
    no AI leg, no network."""
    if parse_formula_request(text) is None:
        return None
    flavour = _flavour_of(text, lang_request)
    return {"ok": True,
            "result": differentiation_result(flavour),
            "intro": None, "followup_note": None}


__all__ = ["parse_formula_request", "handle_message",
           "differentiation_result"]
