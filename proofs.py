"""Wave 95: proof questions ("prove that ..."), handled honestly.

Three tiers, in order:

1. VERIFIABLE IDENTITIES. The statement after the proof phrase
   must be a single equation whose two sides parse as maths
   (a strict shape guard keeps prose out). The identity is
   verified with SymPy (simplify / trigsimp / expand_log on
   LHS - RHS). Only when SymPy confirms it do we answer, with
   a derivation built from the actual transformation path
   (expand / expand_trig / trigsimp / factor / cancel / log
   rules) that takes LHS to RHS. If SymPy cannot verify, this
   layer returns None — a false or unprovable "identity" is
   NEVER dressed up as a proof, and the existing behaviour
   (e.g. the trig solver's own "Not an identity") stands.

2. TEXTBOOK PROOFS. Irrationality of sqrt(2), sqrt(3), sqrt(5):
   the standard contradiction proof, served verbatim from
   proofs_data.py in the question's language (English / Hindi;
   Hinglish asks get the English text — see wave notes).
   Wave 101 adds the three Pythagorean identities to this
   tier: tier 1 "proved" sin²x + cos²x = 1 with one step
   labelled "using sin²x + cos²x = 1" — the identity citing
   itself — so sin²+cos² (right triangle), sec²−tan² and
   cosec²−cot² (dividing sin²+cos² = 1 by cos² / sin²) are
   served as genuine textbook derivations from proofs_data.py
   instead. Tier 1 also refuses, from Wave 101, to present a
   path whose "pythag" step would cite the very statement
   being proved; such a statement falls back to the honest
   LHS − RHS verification display.

3. Everything else returns None: geometry proofs, general
   theorems and anything unparseable fall through to the
   existing chain untouched.

Detection is deliberately tight: an explicit proof phrase
("prove", "show that", "verify that", सिद्ध, साबित कर,
"siddh karo", "prove karo") is required. Ordinary questions
that merely contain the word "that" never reach this layer.

Wave 102: the phrase may also TRAIL the statement — the
standard NCERT exercise order ("sec²θ − tan²θ = 1 सिद्ध
करो", "sin²A + cos²A = 1 siddh karo"). Detection already
fired on those (the phrase regex searches the whole text),
but _statement only stripped the filler verbs ("karo",
करो, "it" of "prove it") at the START of the text, so a
trailing filler survived into the statement and poisoned
the parse — the ask fell through to a concept card or the
not-found line. _statement now strips the same filler at
the end too. The gate is unchanged: no proof phrase
anywhere, no proof.

Result dicts follow the house shape (type / op / answer /
steps) with fallback_kind == "proof" and source == "proofs",
so no renderer changes are needed and the AI-upgrade layer
(which keys on other kinds) never rewrites a proof.
"""
import re

import sympy as sp

from solver.expression_parser import parse_expression
from proofs_data import PROOFS, PYTHAGOREAN_PROOFS

# ---------------------------------------------------------------------------
# Detection
# ---------------------------------------------------------------------------

_PROOF_PHRASE = re.compile(
    r"\bproof\b"
    r"|\bprove\b"
    r"|\bshow\s+that\b"
    r"|\bverify\s+that\b"
    r"|सिद्ध"
    r"|साबित\s*करो?"
    r"|\bsiddh\b"
    r"|\bsa{1,2}bito?\s+karo?\b",
    re.IGNORECASE,
)

# Connectors / filler verbs that may sit between the phrase
# and the statement ("prove karo ki X", "सिद्ध करो कि X").
_CONNECTOR = re.compile(
    r"^\s*(?:that|karo|kijiye|ki|कि|kro|kar|करो|कीजिए|करें|ke)"
    r"(?=\s|$)\s*",
    re.IGNORECASE)

# Wave 102: the same filler, trailing the statement ("X = 1
# siddh karo", "X = 1 सिद्ध करो", "X = 1 prove it"). After
# the proof phrase itself is removed, one of these verbs is
# often left dangling at the end; left in place it is prose
# inside the statement and the shape guard in
# _clean_for_parse rightly rejects the side. None of these
# tokens can end a real maths statement (the guard rejects
# them all anyway), so stripping them here can only rescue
# statements that never parsed before.
_TRAILING_FILLER = re.compile(
    r"(?:\s+|^)(?:that|karo|kijiye|ki|कि|kro|kar|करो|कीजिए"
    r"|करें|ke|it)\s*\.?\s*$",
    re.IGNORECASE)

_FUNCS = ("sin", "cos", "tan", "cot", "sec", "csc", "log")

_GREEK = (("theta", "u", "θ"), ("alpha", "v", "α"),
          ("beta", "w", "β"), ("gamma", "z", "γ"))


def _has_proof_intent(question):
    return bool(_PROOF_PHRASE.search(str(question or "")))


def _statement(question):
    """The question with every proof phrase (and the filler
    connectors around it) removed — the bare statement to
    prove."""
    text = _PROOF_PHRASE.sub(" ", str(question or ""))
    text = text.strip()
    while True:
        stripped = _CONNECTOR.sub("", text)
        if stripped == text:
            break
        text = stripped
    # Wave 102: the filler can also survive at the END, when
    # the phrase trailed the statement ("X = 1 siddh karo"
    # leaves "X = 1 karo" once "siddh" is removed). Strip it
    # the same way, repeatedly ("prove karo" can leave one
    # filler behind another).
    while True:
        stripped = _TRAILING_FILLER.sub("", text)
        if stripped == text:
            break
        text = stripped
    # A connector can also survive mid-text ("prove karo ki X"):
    # phrase removal leaves "ki X", handled above; a trailing
    # full stop is punctuation, not maths.
    return text.strip().rstrip(".").strip()


# ---------------------------------------------------------------------------
# Tier 2: textbook irrationality proofs
# ---------------------------------------------------------------------------

_DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")

_ROOT_RE = re.compile(
    r"(?:√|sqrt|root|वर्गमूल)\s*\(?\s*(\d+)")


def _irrationality_result(question, hindi):
    q = str(question or "")
    qn = q.translate(_DEV_DIGITS)
    radicands = set(_ROOT_RE.findall(qn))
    if len(radicands) != 1:
        return None
    n = radicands.pop()
    entry = PROOFS.get(n)
    if entry is None:
        return None
    low = qn.lower()
    # "aprimey" is the common Roman misspelling of aparimey
    # (Wave 102: "√2 aprimey hai siddh karo" was served a
    # concept card because only the book spelling matched).
    if not ("irrational" in low or "अपरिमेय" in q
            or "aparimey" in low or "aprimey" in low):
        return None
    lang = "hi" if hindi else "en"
    statement = entry["statement"][lang]
    return {
        "type": "Proof",
        "op": "proof_irrational",
        "answer": statement + (" — सिद्ध हुआ ✔" if hindi
                               else " — proved ✔"),
        "steps": list(entry["steps"][lang]),
        "fallback": True,
        "fallback_kind": "proof",
        "source": "proofs",
        "verified": True,
    }


# ---------------------------------------------------------------------------
# Tier 1: SymPy-verified identities
# ---------------------------------------------------------------------------

def _clean_for_parse(text):
    """Prepare one side of the identity for parse_expression.

    Returns (cleaned_text, display_subs, used_degrees) or None
    when the text is prose, not maths (the shape guard).

    The app parser mishandles bare function products —
    "2 sin A cos A" became sin(A·cos(A)) — so function
    applications are parenthesised explicitly here first:
    sin^2 A -> (sin(A))^2, sin 2A -> sin(2*A), sin A -> sin(A),
    sin 30 -> sin(30*pi/180) (school identities are in degrees).
    """
    t = " " + str(text or "").strip() + " "
    subs = {}
    # Greek: symbols and names -> placeholder letters (as the
    # trig solver does), remembering how to display them back.
    for name, letter, symbol in _GREEK:
        if symbol in t:
            t = t.replace(symbol, f" {letter} ")
            subs[letter] = symbol
        elif re.search(rf"\b{name}\b", t, flags=re.I):
            t = re.sub(rf"\b{name}\b", letter, t, flags=re.I)
            subs[letter] = name
    t = re.sub(r"\bcosec\b", "csc", t, flags=re.I)
    # Wave 102: unicode superscripts ("sec²θ") — ² is a
    # Unicode word character, so it glues onto the function
    # name, defeats every \b-bounded pass below and leaves
    # "sec" standing in the residual, where the shape guard
    # reads it as prose. Normalise to ^n first, inserting the
    # space the ^n passes expect when the argument is typed
    # attached ("sin²A" -> "sin^2 A", exactly the ASCII form,
    # so downstream behaviour is inherited unchanged). Sides
    # written this way never parsed before, so nothing
    # working moves.
    t = re.sub(r"²(?=[A-Za-z0-9])", "^2 ", t)
    t = re.sub(r"³(?=[A-Za-z0-9])", "^3 ", t)
    t = t.replace("²", "^2").replace("³", "^3")
    t = t.replace("√", "sqrt").replace("−", "-").replace("×", "*")

    degrees = False

    def _pow(m):
        arg = m.group(3)
        if arg.isdigit():
            # sin^2 30: the numeric angle is in degrees.
            return f"({m.group(1)}({arg}*pi/180))^{m.group(2)}"
        return f"({m.group(1)}({arg}))^{m.group(2)}"

    # sin^2 A / sin^2 30 (before the bare passes below)
    t = re.sub(r"\b(sin|cos|tan|cot|sec|csc)\s*\^\s*(\d+)\s+"
               r"([A-Za-z]|\d+)", _pow, t)
    # sin 2A -> sin(2*A)
    t = re.sub(r"\b(sin|cos|tan)\s+2\s*([A-Za-z])\b",
               r"\1(2*\2)", t)
    # sin 30 -> sin(30*pi/180): numeric args are degrees
    def _num(m):
        nonlocal degrees
        degrees = True
        return f"{m.group(1)}({m.group(2)}*pi/180)"
    t = re.sub(r"\b(sin|cos|tan|cot|sec|csc)\s+(\d+(?:\.\d+)?)\b",
               _num, t)
    # sin A -> sin(A); log a -> log(a)
    t = re.sub(r"\b(sin|cos|tan|cot|sec|csc|log)\s+([A-Za-z])\b",
               r"\1(\2)", t)
    t = re.sub(r"\blog\s+(\d+(?:\.\d+)?)\b", r"log(\1)", t)

    # Shape guard: after removing function names, any remaining
    # long word is prose ("solution", "angles", "degrees",
    # Devanagari text) — not an identity side. Two-letter
    # products (ab, xy) are maths, so only a small stoplist of
    # two-letter prose words is rejected at that length.
    residual = t
    for fn in _FUNCS + ("sqrt", "pi", "exp"):
        residual = re.sub(rf"\b{fn}\b", " ", residual)
    if any("ऀ" <= ch <= "ॿ" for ch in residual):
        return None
    if re.search(r"[A-Za-z]{3,}", residual):
        return None
    if re.search(r"\b(is|of|to|an|be|in|on|or|if|so|no|by)\b",
                 residual):
        return None
    if not re.search(r"[A-Za-z0-9]", residual):
        return None
    return t.strip(), subs, degrees


def _disp(expr, subs):
    """House-style display: ^ for powers, · for products,
    placeholders back to the student's own Greek letters."""
    if subs:
        expr = expr.subs({sp.Symbol(k): sp.Symbol(v)
                          for k, v in subs.items()})
    s = sp.sstr(expr)
    # cos(A)^(-2) reads as 1/cos(A)^2 in school books.
    s = re.sub(r"([A-Za-z]+\([^()]*\)|[A-Za-z])\*\*\(-(\d+)\)",
               r"1/\1^\2", s)
    s = s.replace("**", "^").replace("*", "·")
    s = s.replace("pi", "π").replace("csc(", "cosec(")
    s = s.replace("sqrt", "√")
    return s


def _verified(lhs, rhs):
    """True only when SymPy proves LHS == RHS."""
    try:
        if sp.simplify(lhs - rhs) == 0:
            return True
    except Exception:
        pass
    try:
        if sp.trigsimp(lhs - rhs) == 0:
            return True
    except Exception:
        pass
    try:
        if sp.simplify(sp.expand_log(lhs, force=True)
                       - sp.expand_log(rhs, force=True)) == 0:
            return True
    except Exception:
        pass
    try:
        return sp.fu(lhs - rhs) == 0
    except Exception:
        return False


_LABELS = {
    "expand": ("expanding", "विस्तार करने पर"),
    "expand_trig": ("expanding the double-angle formula",
                    "द्वि-कोण सूत्र से"),
    "rewrite_sincos": ("writing in sin and cos",
                       "sin और cos में लिखने पर"),
    "pythag": ("using sin²x + cos²x = 1",
               "sin²x + cos²x = 1 से"),
    "trigsimp": ("simplifying", "सरल करने पर"),
    "simplify": ("simplifying", "सरल करने पर"),
    "factor": ("factorising", "गुणनखंड करने पर"),
    "cancel": ("simplifying", "सरल करने पर"),
    "expand_log": ("using the log rules", "log नियम से"),
}


def _pythagoras(e):
    """One textbook step: replace sin²t by 1 - cos²t (or the
    mirror) wherever a squared trig term appears, then tidy.
    This is the move school proofs actually make — trigsimp
    instead folds 2 sin t cos t into sin 2t, which reads as a
    step backwards when the target keeps 2 sin t cos t."""
    args = {a.args[0] for a in e.atoms(sp.sin, sp.cos) if a.args}
    for t in args:
        for f, g in ((sp.sin, sp.cos), (sp.cos, sp.sin)):
            if e.has(f(t) ** 2):
                # NOT sp.simplify: it folds 2 sin t cos t into
                # sin 2t. together + cancel only merges the
                # fractions and lets the -g² + g² pair cancel.
                out = sp.cancel(sp.together(
                    e.subs(f(t) ** 2, 1 - g(t) ** 2)))
                if out != e:
                    return out
    return e


def _sincos(e):
    """Write tan / cot / sec / cosec in sin and cos, by direct
    substitution. (SymPy's own rewrite() is unusable here: it
    turned sin A into cos(A - pi/2) and left sec A untouched.)"""
    e = e.replace(lambda x: isinstance(x, sp.tan),
                  lambda x: sp.sin(x.args[0]) / sp.cos(x.args[0]))
    e = e.replace(lambda x: isinstance(x, sp.cot),
                  lambda x: sp.cos(x.args[0]) / sp.sin(x.args[0]))
    e = e.replace(lambda x: isinstance(x, sp.sec),
                  lambda x: 1 / sp.cos(x.args[0]))
    e = e.replace(lambda x: isinstance(x, sp.csc),
                  lambda x: 1 / sp.sin(x.args[0]))
    return e


def _double_angles(e):
    out = set()
    for a in e.atoms(sp.sin, sp.cos, sp.tan):
        arg = a.args[0]
        if arg.is_Mul and sp.Integer(2) in arg.args:
            out.add(a.func)
    return out


def _transform_path(lhs, rhs, has_trig, has_log):
    """Walk LHS toward RHS with real SymPy transforms.

    Returns a list of (label_key, expression) for each distinct
    new form, ending at RHS — or None when no honest path is
    found (the caller then uses the LHS − RHS display, which
    is still the actual verification, never an invented step).
    """
    transforms = [("expand", lambda e: sp.expand(e))]
    if has_trig:
        # expand_trig only when a double angle is actually
        # present — otherwise it "expands" sec² into cos^-2
        # under a double-angle label, which is the wrong story.
        if _double_angles(lhs) | _double_angles(rhs):
            transforms.append(("expand_trig",
                               lambda e: sp.expand_trig(e)))
        transforms.append(("rewrite_sincos", _sincos))
    transforms.append(("factor", lambda e: sp.factor(e)))
    transforms.append(("cancel", lambda e: sp.cancel(e)))
    if has_trig:
        transforms.append(("pythag", _pythagoras))
        transforms.append(("trigsimp",
                           lambda e: sp.trigsimp(e)))
    if has_log:
        transforms.append(("expand_log",
                           lambda e: sp.expand_log(e, force=True)))
    transforms.append(("simplify", lambda e: sp.simplify(e)))

    # A transform that INVENTS a double angle the question
    # never had (trigsimp folding 2 sin A cos A into sin 2A)
    # reads as a step backwards — skip such results.
    allowed_doubles = _double_angles(lhs) | _double_angles(rhs)

    seen = {lhs}
    path = []
    cur = lhs
    for key, fn in transforms:
        if cur == rhs:
            break
        try:
            nxt = fn(cur)
        except Exception:
            continue
        if nxt == cur or nxt in seen:
            continue
        if _double_angles(nxt) - allowed_doubles:
            continue
        seen.add(nxt)
        path.append((key, nxt))
        cur = nxt
        if len(path) > 6:
            return None
    if cur == rhs:
        return path
    # Meeting in the middle: transform RHS the same way.
    # expand_trig is skipped here — it rewrites sec² as
    # cos(A)^(-2), which is the same form but the wrong story
    # for a "RHS = ..." line.
    for key, fn in transforms:
        if key == "expand_trig":
            continue
        try:
            rform = fn(rhs)
        except Exception:
            continue
        if rform == cur and rform != rhs:
            path.append((key + "_rhs", rform))
            return path
    return None


def _parse_identity(question):
    """Shared front half of the identity tiers: the proof
    statement, cleaned and parsed. Returns (left_text,
    right_text, lhs, rhs, subs) or None when the statement is
    not a single parseable equation."""
    stmt = _statement(question)
    if stmt.count("=") != 1 or len(stmt) > 140:
        return None
    left_text, right_text = (s.strip() for s in stmt.split("=", 1))
    if not left_text or not right_text:
        return None
    cleaned_l = _clean_for_parse(left_text)
    cleaned_r = _clean_for_parse(right_text)
    if cleaned_l is None or cleaned_r is None:
        return None
    subs = dict(cleaned_l[1])
    subs.update(cleaned_r[1])
    try:
        lhs = parse_expression(cleaned_l[0])
        rhs = parse_expression(cleaned_r[0])
    except Exception:
        return None
    if not isinstance(lhs, sp.Expr) or not isinstance(rhs, sp.Expr):
        return None
    return left_text, right_text, lhs, rhs, subs


# ---------------------------------------------------------------------------
# Tier 2b (Wave 101): the Pythagorean identities, as textbook
# derivations — the tier-1 transform path proves sin²+cos² = 1
# by citing it, so these three are recognised structurally and
# served from proofs_data.py.
# ---------------------------------------------------------------------------

def _term_slot(term, slot_bases):
    """Which slot is `term` a nonzero constant multiple of?
    slot_bases is a list of slots, each a list of equivalent
    base forms (sec²g and cos(g)^-2 are the same slot). Returns
    the slot index, "const" for a bare nonzero constant, or
    None."""
    if not term.free_symbols:
        return "const" if term != 0 else None
    for i, bases in enumerate(slot_bases):
        for base in bases:
            try:
                q = sp.cancel(term / base)
            except Exception:
                continue
            if q != 0 and not q.free_symbols:
                return i
    return None


def _pythag_family(lhs, rhs):
    """Classify a parsed identity as one of the three
    Pythagorean identities — in ANY arrangement (sides
    swapped, terms moved across, both sides scaled) — or None.

    The statement, exactly as written, must consist only of
    constant multiples of the family's two squared functions
    of ONE common argument g, plus a constant term:
    sin²g + cos²g = 1, sec²g − tan²g = 1, cosec²g − cot²g = 1.
    Anything richer — (sin A + cos A)² = 1 + 2 sin A cos A —
    is a consequence OF the identity, not the identity
    itself, and returns None. Returns (key, g)."""
    expr = lhs - rhs
    terms = (sp.Add.make_args(expr) if isinstance(expr, sp.Add)
             else (expr,))

    def _args(fn):
        return {a.args[0] for a in expr.atoms(fn) if a.args}

    families = []
    sin_args, cos_args = _args(sp.sin), _args(sp.cos)
    if len(sin_args) == 1 and sin_args == cos_args:
        g = next(iter(sin_args))
        families.append(("sin_cos", g,
                         [[sp.sin(g) ** 2], [sp.cos(g) ** 2]]))
    sec_args, tan_args = _args(sp.sec), _args(sp.tan)
    if len(tan_args) == 1 and (sec_args == tan_args
                               or (not sec_args
                                   and cos_args == tan_args)):
        g = next(iter(tan_args))
        families.append(("sec_tan", g,
                         [[sp.sec(g) ** 2, sp.cos(g) ** -2],
                          [sp.tan(g) ** 2]]))
    csc_args, cot_args = _args(sp.csc), _args(sp.cot)
    if len(cot_args) == 1 and (csc_args == cot_args
                               or (not csc_args
                                   and sin_args == cot_args)):
        g = next(iter(cot_args))
        families.append(("cosec_cot", g,
                         [[sp.csc(g) ** 2, sp.sin(g) ** -2],
                          [sp.cot(g) ** 2]]))
    for key, g, slot_bases in families:
        slots = set()
        for term in terms:
            slot = _term_slot(term, slot_bases)
            if slot is None:
                break
            slots.add(slot)
        else:
            if slots == {0, 1, "const"}:
                return key, g
    return None


def _pythagoras_theorem_result(question, hindi):
    """A general similarity proof of the Pythagorean theorem."""
    q = str(question or "").lower()
    if not ("pythagoras" in q or "pythagorean" in q):
        return None
    if not re.search(r"\b(?:proof|prove|siddh|pramaan|praman)\w*\b", q):
        return None
    if re.search(r"\d+\s*(?:cm|mm|m)\b", q):
        return None
    if hindi:
        steps = [
            "मान लें ABC एक समकोण त्रिभुज है, जहाँ ∠C = 90°।",
            "C से कर्ण AB पर CD लंब खींचें; D, AB पर स्थित है।",
            "AA समानता से △ACD ∼ △ABC, इसलिए AC/AB = AD/AC और AC² = AB × AD।",
            "इसी प्रकार △CBD ∼ △ABC, इसलिए BC/AB = DB/BC और BC² = AB × DB।",
            "दोनों समीकरण जोड़ने पर AC² + BC² = AB(AD + DB)।",
            "क्योंकि AD + DB = AB, इसलिए AC² + BC² = AB²। यही पाइथागोरस प्रमेय है।",
        ]
        answer = "पाइथागोरस प्रमेय सिद्ध हुआ: AC² + BC² = AB²।"
    else:
        steps = [
            "Let ABC be a right-angled triangle with ∠C = 90°.",
            "Draw CD perpendicular to the hypotenuse AB, meeting it at D.",
            "By AA similarity, △ACD ∼ △ABC. Hence AC/AB = AD/AC, so AC² = AB × AD.",
            "Similarly, △CBD ∼ △ABC. Hence BC/AB = DB/BC, so BC² = AB × DB.",
            "Add the two equations: AC² + BC² = AB(AD + DB).",
            "Since AD + DB = AB, AC² + BC² = AB². Therefore a² + b² = c².",
        ]
        answer = "Pythagoras theorem proved: a² + b² = c²."
    return {
        "type": "Proof",
        "op": "pythagoras_theorem_proof",
        "answer": answer,
        "steps": steps,
        "fallback": True,
        "fallback_kind": "proof",
        "source": "proofs",
        "verified": True,
    }


def _pythagorean_result(question, hindi):
    """The textbook proof for a Pythagorean identity, or
    None. Fires only when the parsed statement IS one of the
    three identities (any arrangement), the argument is a
    single symbol (so the proof can name the student's own
    variable), and SymPy verifies the identity."""
    parsed = _parse_identity(question)
    if parsed is None:
        return None
    left_text, right_text, lhs, rhs, subs = parsed
    fam = _pythag_family(lhs, rhs)
    if fam is None:
        return None
    key, g = fam
    if not isinstance(g, sp.Symbol):
        return None
    if not _verified(lhs, rhs):
        return None
    entry = PYTHAGOREAN_PROOFS.get(key)
    if entry is None:
        return None
    var = subs.get(g.name, g.name)
    lang = "hi" if hindi else "en"
    body = [line.format(v=var) for line in entry["steps"][lang]]
    steps = [f"LHS = {left_text}"] + body + ["= RHS"]
    statement_disp = f"{left_text} = {right_text}"
    return {
        "type": "Proof",
        "op": "proof_identity",
        "answer": statement_disp + (" — सिद्ध हुआ ✔ (identity proved)"
                                    if hindi else
                                    " — identity proved ✔"),
        "steps": steps,
        "fallback": True,
        "fallback_kind": "proof",
        "source": "proofs",
        "verified": True,
    }


def _identity_result(question, hindi):
    parsed = _parse_identity(question)
    if parsed is None:
        return None
    left_text, right_text, lhs, rhs, subs = parsed
    stmt = _statement(question)
    if len(lhs.free_symbols | rhs.free_symbols) > 4:
        return None
    if not _verified(lhs, rhs):
        return None

    has_trig = any(fn in stmt for fn in
                   ("sin", "cos", "tan", "cot", "sec", "csc"))
    has_log = "log" in stmt
    li = 1 if hindi else 0
    # The framing lines echo the student's own statement text;
    # only the intermediate forms come from SymPy.
    steps = [f"LHS = {left_text}"]
    path = _transform_path(lhs, rhs, has_trig, has_log)
    if path:
        # Wave 101 audit: the "pythag" step is labelled with
        # the identity sin²x + cos²x = 1 itself. When the
        # statement being proved IS that identity (any
        # arrangement), that step cites the conclusion —
        # circular. Such statements are normally served by
        # the textbook layer before this one; any that still
        # reach here (e.g. a compound argument the textbook
        # matcher declines) must not be dressed as a
        # derivation: discard the path so the honest
        # LHS − RHS verification display below is used.
        fam = _pythag_family(lhs, rhs)
        if fam is not None and fam[0] == "sin_cos" and any(
                k.replace("_rhs", "") == "pythag" for k, _ in path):
            path = None
    if path is not None and not path:
        # Already equal at parse time (a numeric identity like
        # sin^2 30 + cos^2 30, whose values the parser knows).
        steps.append(f"= {_disp(rhs, subs)}  "
                     f"({_LABELS['simplify'][li]})")
    elif path:
        for key, form in path:
            base = key.replace("_rhs", "")
            label = _LABELS.get(base, _LABELS["simplify"])[li]
            if key.endswith("_rhs"):
                steps.append(f"RHS = {right_text} = "
                             f"{_disp(form, subs)}  ({label})")
            else:
                steps.append(f"= {_disp(form, subs)}  ({label})")
    else:
        # No clean one-sided path: show the verification itself
        # (LHS - RHS simplifies to 0) — true, but labelled as a
        # check, not dressed as a textbook derivation.
        steps.append(f"LHS - RHS = {left_text} - ({right_text})")
        steps.append(("सरल करने पर LHS - RHS = 0"
                      if hindi else
                      "Simplifying, LHS - RHS = 0"))
    steps.append("= RHS")
    statement_disp = f"{left_text} = {right_text}"
    return {
        "type": "Proof",
        "op": "proof_identity",
        "answer": statement_disp + (" — सिद्ध हुआ ✔ (identity proved)"
                                    if hindi else
                                    " — identity proved ✔"),
        "steps": steps,
        "fallback": True,
        "fallback_kind": "proof",
        "source": "proofs",
        "verified": True,
    }


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def proof_result(question, hindi=False, lang_request=None):
    """The Wave 95 proof answer for `question`, or None.

    None means: not a proof ask, or a proof ask this wave
    cannot honestly answer — the caller's chain runs exactly
    as before.

    Language follows the question's SCRIPT (the app's
    auto-match rule): a Devanagari question gets the Hindi
    proof text and labels; a Roman question — English or
    Hinglish — gets English. (The caller's `hindi` flag is
    marker-based and fires for Roman Hinglish too, which
    would have served a Devanagari proof to a student who
    typed in Roman letters.)

    Wave 130: when an explicit Wave-107 language request is
    in force (`lang_request` is not None), the request wins
    over the script rule — the caller's `hindi` flag already
    encodes the request (True for "hi"/"hinglish", False for
    "en"), so it is used as passed. A Hinglish request still
    lands on the Roman/English proof text, matching this
    layer's documented Roman behaviour. With no request
    (`lang_request=None`) the script rule above runs exactly
    as before."""
    if not question or not _has_proof_intent(question):
        return None
    if lang_request is None:
        hindi = any("ऀ" <= ch <= "ॿ"
                    for ch in str(question))
    try:
        result = _irrationality_result(question, hindi)
        if result is not None:
            return result
        result = _pythagoras_theorem_result(question, hindi)
        if result is not None:
            return result
        result = _pythagorean_result(question, hindi)
        if result is not None:
            return result
        return _identity_result(question, hindi)
    except Exception:
        return None


__all__ = ["proof_result"]
