"""Wave 96 — doubt follow-up ("ye step samjhao").

After Ganitra answers a question, a student often wants just ONE
step of THAT answer explained again, more simply: "ye step samajh
nahi aaya", "dusra step samjhao", "why did you divide by 3",
"ye kaise aaya". Until this wave those messages were treated as
brand-new questions and died in the not-found one-liner.

How it works (fully deterministic — no AI calls):

* ``parse_followup(question)`` decides whether a chat message is
  a follow-up about the PREVIOUS answer, and if so which step it
  points at (explicit number/ordinal, an operation hint like
  "divide by 3", next/previous relative to the last explained
  step, or unspecified -> the last working step). The detector is
  deliberately conservative: strong signals (a step reference, a
  confusion phrase, "kaise aaya", "why did you ...") are required,
  OR the message must consist of nothing but follow-up filler
  words ("samjhao", "explain this step"). A fresh question that
  merely starts with "samjhao" ("samjhao HCF kya hota hai") is a
  concept question and is NEVER claimed — see the veto battery in
  test/test_wave96.py.

* The previous answer's steps are recovered from its result dict
  (``result["steps"]`` — the solver's own plain lines). That dict
  is what the chat path keeps as ``session["last_result"]`` AND
  what the client stores inside the saved chat thread
  (``messages[].data.result``), so the same recovery works for a
  reopened chat: steps were stored structurally all along.

* ``build_doubt_response(...)`` re-explains JUST the referenced
  step from its own text: what was done, why (from the step's own
  lead-in label / the transformation from the previous step), and
  a tiny canonical example for the operation involved — in the
  student's language (English / Hinglish / Devanagari Hindi).
  It returns None when there is nothing honest to explain (no
  previous answer, no steps, step number out of range, operation
  not present in any step): the caller then falls through to the
  normal solve path, whose fallback layer answers with the app's
  honest one-liner. A step is NEVER invented.
"""

import re

from i18n import result_is_plain

__all__ = ["parse_followup", "working_steps", "eligible_result",
           "build_doubt_response", "style_for"]


# ------------------------------------------------------------------ #
# Step recovery
# ------------------------------------------------------------------ #

_STEP_PREFIX = re.compile(
    r"^(solution|final answer|answer|hal|uttar|हल|उत्तर)\s*[:\-]\s*",
    re.IGNORECASE)


def working_steps(result):
    """The previous answer's WORKING steps: ``result["steps"]``
    minus a trailing line that merely restates the final answer
    (the chat drops that line from the displayed steps too, so a
    student's "last step" is the last line that does work)."""
    if not isinstance(result, dict):
        return []
    steps = [str(s).strip() for s in (result.get("steps") or [])
             if str(s).strip()]
    answer = str(result.get("answer", "") or "").strip()
    if len(steps) > 1 and answer:
        core = _STEP_PREFIX.sub("", steps[-1]).strip()
        if core == answer or steps[-1] == answer:
            steps = steps[:-1]
    return steps


def eligible_result(result):
    """True when `result` is a previous answer whose steps can be
    re-explained: a real payload with at least one working step,
    not a solver error and not one of the plain one-liners
    (not-found / science guard / greeting / vague)."""
    if not isinstance(result, dict):
        return False
    if result.get("op") == "error":
        return False
    if result_is_plain(result):
        return False
    return len(working_steps(result)) >= 1


# ------------------------------------------------------------------ #
# Follow-up detection
# ------------------------------------------------------------------ #

_ORDINALS = {
    "pehla": 1, "pehle": 1, "pahla": 1, "first": 1,
    "dusra": 2, "doosra": 2, "dusre": 2, "doosre": 2, "second": 2,
    "tisra": 3, "teesra": 3, "tisre": 3, "third": 3,
    "chautha": 4, "chautha": 4, "fourth": 4,
    "paanchva": 5, "panchva": 5, "paanchwan": 5, "fifth": 5,
    "chhatha": 6, "sixth": 6,
    "saatva": 7, "seventh": 7,
    "aathva": 8, "eighth": 8,
    "पहला": 1, "पहले": 1, "दूसरा": 2, "दूसरे": 2,
    "तीसरा": 3, "तीसरे": 3, "चौथा": 4, "चौथे": 4,
    "पाँचवाँ": 5, "पाँचवे": 5, "छठा": 6, "सातवाँ": 7, "आठवाँ": 8,
}
_LAST_WORDS = {"aakhri", "akhri", "aakhir", "last", "antim",
               "आखिरी", "आखरी", "अंतिम"}
_NEXT_WORDS = {"agla", "agle", "next", "अगला", "अगले"}
_PREV_WORDS = {"pichla", "pichle", "previous", "पिछला", "पिछले"}
_STEP_WORDS = {"step", "steps", "चरण", "स्टेप"}
_EXPLAIN_WORDS = {"samjhao", "samajhao", "samajhaao",
    "samjhaao", "samjhaiye", "samjhaye", "samjhado",
                  "samjha", "समझाओ", "समझाइए", "समझा", "explain",
                  "batao", "बताओ", "बताइए"}

_CONFUSION = (
    "samajh nahi", "samajh nhi", "samjh nahi", "samajh me nahi",
    "samajh mein nahi", "nahi samajh", "nhi samajh",
    "nahi samjha", "nahi samjhi", "nahi samjhe",
    "samajh nahi aya", "samajh nhi aya",
    "समझ नहीं", "समझ नही", "समझ में नहीं",
    "don't understand", "do not understand", "did not understand",
    "not understand", "samajh nahi aaya", "समझ नहीं आया",
    "not clear", "clear nahi", "clear नहीं",
)
_KAISE = ("kaise aaya", "ye kaise", "yeh kaise", "कैसे आया",
          "how did", "how come", "कैसे हुआ", "kaise hua")
_WHY = ("why did you", "why have you", "kyun kiya", "kyu kiya",
        "क्यों किया", "kyun diya", "kyu diya", "क्यों दिया",
        "kyun liya", "क्यों लिया")
_AGAIN = ("phir se", "फिर से", "dobara", "दोबारा")

# A message carrying one of these is asking about a NEW topic —
# a concept question, never a follow-up (unless it ALSO carries an
# explicit step number, handled by the caller order below).
_CONCEPT_VETO = (
    "kya hai", "kya hota", "kya hote", "kya hoti", "matlab",
    "what is", "what are", "define", "definition",
    "क्या है", "क्या होता", "क्या होते", "formula kya",
)

# Words that may appear in a bare follow-up and carry no new
# question payload. The weak-signal path fires only when NOTHING
# outside this vocabulary remains.
_FILLER = _EXPLAIN_WORDS | _STEP_WORDS | _LAST_WORDS | _NEXT_WORDS \
    | _PREV_WORDS | set(_ORDINALS) | {
        "ye", "yeh", "is", "this", "that", "the", "a", "an",
        "wala", "wale", "wali", "one", "ko", "ka", "ki", "ke",
        "me", "mein", "hai", "na", "zara", "aur", "or", "phir",
        "se", "dobara", "again", "please", "plz", "bro", "bhai",
        "ek", "bar", "baar", "do", "karke", "krke", "aap", "tum",
        "mujhe", "samajh", "nahi", "nhi", "aaya", "aayi",
        "समझ", "नहीं", "नही", "आया", "यह", "ये", "इस", "वाला",
        "वाले", "फिर", "से", "मुझे", "एक", "बार", "और", "का",
        "की", "को", "में", "है", "चरण", "बताओ",
        "no", "number", "num", "wala", "step",
        # Wave 370: a bare language-switch explain ("hindi mai
        # samajhao", "explain in english") is about the SAME
        # answer — language words carry no new payload, so
        # they must not veto the weak path (it fell through to
        # a fresh solve and served an incomplete answer).
        "hindi", "english", "hinglish", "mai", "in", "language",
        "bhasha", "हिंदी", "हिन्दी", "अंग्रेजी", "अंग्रेज़ी",
        # Wave 377: same-example / named-rule follow-ups —
        # "isi example ko hindi mai samjhao", "same example
        # hindi mai samjhao", "product rule hindi mai
        # samjhao" point at the PREVIOUS answer (its example,
        # its rule), yet none was claimed: they fell through
        # as fresh questions and lost the context (a generic
        # card / different example, often in English). These
        # words carry no new payload of their own. Safety:
        # build_doubt_response returns None when a named rule
        # does not match the previous answer, so a genuinely
        # fresh "product rule samjhao" after another topic
        # still falls through to the concept layer; and the
        # concept veto ("kya hota hai") still wins above.
        "isi", "usi", "same", "example", "udahaaran",
        "udaharan", "product", "rule", "niyam", "guna",
        "इसी", "उसी", "उदाहरण", "प्रोडक्ट", "नियम", "गुणन",
    }

_OP_HINT_PATTERNS = (
    ("divide", r"(?:divide|division|bhaag|भाग|divide\s+by)"
               r"[^0-9]{0,12}?(\d+(?:\.\d+)?)"),
    ("divide", r"(\d+(?:\.\d+)?)\s*(?:se|से)\s*(?:bhaag|भाग)"),
    ("multiply", r"(?:multiply|guna|गुणा|times)"
                 r"[^0-9]{0,12}?(\d+(?:\.\d+)?)"),
    ("multiply", r"(\d+(?:\.\d+)?)\s*(?:se|से)\s*(?:guna|गुणा)"),
    ("add", r"(?:add|jodo|जोड़|plus)[^0-9]{0,12}?(\d+(?:\.\d+)?)"),
    ("subtract", r"(?:subtract|ghatao|घटा|minus)"
                 r"[^0-9]{0,12}?(\d+(?:\.\d+)?)"),
)


def _words(text):
    # Split into words dropping punctuation characters only.
    # (A \w-based cleanup would tear Devanagari words apart —
    # its vowel signs are combining marks, not \w characters.)
    import unicodedata
    out = []
    for tok in str(text).lower().split():
        word = "".join(ch for ch in tok
                       if not unicodedata.category(ch).startswith("P"))
        if word:
            out.append(word)
    return out


# ------------------------------------------------------------------ #
# Wave 148: fresh-request veto. A message that carries a NEW,
# self-contained request is a new question — never a doubt
# about the previous answer — however frustrated its wording.
# The live failure: after a (wrong) answer, "mujhe kuch
# samajh nahi aa raha, tum bhi bekaar ho, 7 ka table hi bata
# do" was claimed by the confusion signal below and the last
# step was re-explained; the student's actual ask — the 7
# times table — was never served. Two fresh shapes veto:
# a multiplication-table request (never a step reference,
# vetoes unconditionally), and a fresh computation sitting
# in its own clause, free of step/confusion words (vetoes
# when no explicit step number is pinned — the concept-veto
# discipline above).
# ------------------------------------------------------------------ #

_TABLE_REQUEST_RE = re.compile(
    r"\d{1,3}\s+(?:ka|ki)\s+table\b"
    r"|\btable\s+of\s+\d{1,3}\b"
    r"|\bmultiplication\s+table\s+of\s+\d{1,3}\b"
    r"|\d{1,3}\s+(?:ka|ki)\s+pahada\b"
    r"|\d{1,3}\s+का\s+पहाड़ा",
    re.I)

_FRESH_COMPUTATION_RES = tuple(re.compile(p) for p in (
    r"\d+(?:\.\d+)?\s*%\s*of\s*\d+",          # 15% of 200
    r"\d+\s*/\s*\d+\s+of\s+\d+",              # 3/5 of 45
    r"\d+(?:\.\d+)?\s*[-+×÷*/]\s*\d+(?:\.\d+)?",  # 2 + 3
    r"\d*\s*[a-z]\s*[-+]\s*\d+(?:\.\d+)?\s*=",    # 3x + 7 =
    r"\d+\s*[a-z]\s*=",                       # 2x =
))

_CLAUSE_OP_WORD_RE = re.compile(
    r"divide|multiply|bhaag|भाग|guna|गुणा|jodo|ghatao|घटा",
    re.I)


def _clause_about_previous(clause):
    """True when a clause points at the PREVIOUS answer: a
    confusion / kaise / why phrase, a step word, an ordinal,
    or an operation word (the op-hint family — "divide by 3"
    is a doubt about a step, not a fresh ask)."""
    if any(p in clause for p in _CONFUSION):
        return True
    if any(p in clause for p in _KAISE):
        return True
    if any(p in clause for p in _WHY):
        return True
    words = set(_words(clause))
    if words & _STEP_WORDS:
        return True
    if words & set(_ORDINALS):
        return True
    return bool(_CLAUSE_OP_WORD_RE.search(clause))


def _has_fresh_computation(text):
    """True when some clause of the message is a fresh,
    self-contained computation and no part of that clause
    points at the previous answer."""
    for clause in re.split(r"[,;।]+", text):
        clause = clause.strip()
        if not clause:
            continue
        if _clause_about_previous(clause):
            continue
        if any(p.search(clause)
               for p in _FRESH_COMPUTATION_RES):
            return True
    return False


def parse_followup(question):
    """Classify a chat message as a doubt follow-up.

    Returns None for an ordinary (fresh) question, else a dict:
    {"index": int|None (0-based explicit step), "relative":
    "next"|"prev"|"last"|None, "op_hint": (op, number)|None}.
    An all-None ref means "unspecified" — the caller explains the
    last working step."""
    raw = str(question or "")
    # Apply the same conservative Roman-Hindi canonicalisation used by
    # the central brain so a typo in a follow-up does not bypass the
    # deterministic doubt layer. Mathematical/English tokens are retained.
    try:
        from langdetect_local import normalize_hinglish_text
        raw = normalize_hinglish_text(raw)
    except Exception:
        pass
    text = " " + raw.lower().strip() + " "
    words = _words(text)
    if not words:
        return None
    wordset = set(words)
    has_step_word = bool(wordset & _STEP_WORDS)

    # --- explicit step reference --------------------------------
    index = None
    m = re.search(r"(?:step|चरण|स्टेप)\s*(?:no\.?|number|नंबर)?"
                  r"\s*(\d+)", text)
    if m is None:
        m = re.search(r"(\d+)\s*(?:st|nd|rd|th)\s*(?:step|चरण)",
                      text)
    if m is not None:
        index = int(m.group(1)) - 1
    if index is None:
        for w in words:
            if w in _ORDINALS and (
                    has_step_word or "wala" in wordset
                    or "वाला" in wordset
                    or any(p in text for p in _CONFUSION)
                    or bool(wordset & _EXPLAIN_WORDS)):
                index = _ORDINALS[w] - 1
                break

    relative = None
    if index is None:
        if wordset & _NEXT_WORDS and (
                has_step_word or wordset & _EXPLAIN_WORDS
                or any(p in text for p in _CONFUSION)):
            relative = "next"
        elif wordset & _PREV_WORDS and (
                has_step_word or wordset & _EXPLAIN_WORDS
                or any(p in text for p in _CONFUSION)):
            relative = "prev"
        elif wordset & _LAST_WORDS and (
                has_step_word or "wala" in wordset
                or "वाला" in wordset):
            relative = "last"

    op_hint = None
    for op, pattern in _OP_HINT_PATTERNS:
        m = re.search(pattern, text)
        if m:
            op_hint = (op, m.group(1))
            break

    confusion = any(p in text for p in _CONFUSION)
    kaise = any(p in text for p in _KAISE)
    why = any(p in text for p in _WHY)
    again = any(p in text for p in _AGAIN) \
        and bool(wordset & _EXPLAIN_WORDS)
    has_explain = bool(wordset & _EXPLAIN_WORDS)

    # Concept veto: a new-topic ask is never a follow-up — unless
    # it pins an explicit step number ("step 2 me HCF kya hai"
    # still points at step 2 of the previous answer).
    if index is None and any(p in text for p in _CONCEPT_VETO):
        return None

    # Wave 148 fresh-request veto (see the section above):
    # a table request is never about a step; a fresh
    # computation in its own clause is a new question riding
    # along, not a doubt — the tone layer cleans its
    # frustration and the normal solve serves it.
    if _TABLE_REQUEST_RE.search(text):
        return None
    if index is None and _has_fresh_computation(text):
        return None

    strong = (index is not None or relative is not None or confusion
              or kaise or why or again or op_hint is not None)
    if strong:
        return {"index": index, "relative": relative,
                "op_hint": op_hint}

    # Weak path: the message is ONLY follow-up filler ("samjhao",
    # "explain this step", "ye step samjhao"). Any leftover word
    # or digit is a new question payload — veto.
    if has_explain:
        if any(ch.isdigit() for ch in text):
            return None
        if any(w not in _FILLER for w in words):
            return None
        return {"index": None, "relative": None, "op_hint": None}
    return None


# ------------------------------------------------------------------ #
# Step explanation
# ------------------------------------------------------------------ #

_OP_MARKS = {
    "divide": ("÷", "/", "divide", "bhaag", "भाग"),
    "multiply": ("×", "*", "·", "multiply", "guna", "गुणा"),
    "add": ("+", "add", "जोड़"),
    "subtract": ("-", "−", "subtract", "घटा"),
}

_TINY_EXAMPLE = {
    "divide": {"en": "Tiny example: 12 ÷ 3 = 4 — dividing just "
                     "splits a number into equal parts.",
               "hinglish": "Chhota example: 12 ÷ 3 = 4 — bhaag "
                           "matlab barabar hisso me baantna.",
               "hindi": "छोटा उदाहरण: 12 ÷ 3 = 4 — भाग मतलब किसी "
                        "संख्या को बराबर हिस्सों में बाँटना।"},
    "multiply": {"en": "Tiny example: 3 × 4 = 12 — multiply means "
                       "add the same number again and again.",
                 "hinglish": "Chhota example: 3 × 4 = 12 — guna "
                             "matlab wahi number baar-baar jodna.",
                 "hindi": "छोटा उदाहरण: 3 × 4 = 12 — गुणा मतलब वही "
                          "संख्या बार-बार जोड़ना।"},
    "add": {"en": "Tiny example: 2 + 3 = 5 — adding just joins "
                  "the two amounts.",
            "hinglish": "Chhota example: 2 + 3 = 5 — jodna matlab "
                        "dono matra ek saath karna.",
            "hindi": "छोटा उदाहरण: 2 + 3 = 5 — जोड़ना मतलब दोनों "
                     "मात्राएँ एक साथ करना।"},
    "subtract": {"en": "Tiny example: 9 − 4 = 5 — subtracting "
                       "takes one amount away from the other.",
                 "hinglish": "Chhota example: 9 − 4 = 5 — ghatana "
                             "matlab ek matra me se dusri nikaalna.",
                 "hindi": "छोटा उदाहरण: 9 − 4 = 5 — घटाना मतलब एक "
                          "मात्रा में से दूसरी निकालना।"},
}

_T = {
    "this_step": {"en": "Step {n}: {step}",
                  "hinglish": "Step {n}: {step}",
                  "hindi": "चरण {n}: {step}"},
    "prev_was": {"en": "Just before this, we had: {prev}",
                 "hinglish": "Isse just pehle humare paas tha: {prev}",
                 "hindi": "इससे ठीक पहले हमारे पास था: {prev}"},
    "offer_next": {
        "en": "If this is clear now, type 'next step samjhao' "
              "and I will explain the next step too.",
        "hinglish": "Ab samajh aa gaya ho to 'agla step samjhao' "
                    "likho — agla step bhi aise hi samjha dunga.",
        "hindi": "अब समझ आ गया हो तो 'अगला चरण समझाओ' लिखिए — "
                 "अगला चरण भी ऐसे ही समझा दूँगा।"},
    "was_last": {
        "en": "This was the last step — the final answer comes "
              "straight from here.",
        "hinglish": "Ye aakhri step tha — final answer seedha "
                    "yahi se aata hai.",
        "hindi": "यह आखिरी चरण था — अंतिम उत्तर सीधा यहीं से "
                 "आता है।"},
    "generic_why": {
        "en": "In this step we simply take the previous line and "
              "work it one small move further — nothing new is "
              "added from outside.",
        "hinglish": "Is step me bas pichli line ko lekar ek "
                    "chhota sa agla move kiya gaya hai — bahar "
                    "se kuch naya nahi joda gaya.",
        "hindi": "इस चरण में बस पिछली पंक्ति को लेकर एक छोटा सा "
                 "अगला कदम बढ़ाया गया है — बाहर से कुछ नया नहीं "
                 "जोड़ा गया।"},
}


def style_for(question, lang=None):
    """Reply style for a follow-up: Devanagari in the message ->
    Hindi; a Roman-script message in a Hindi session -> Hinglish;
    everything else -> English.

    Wave 377: an EXPLICIT language ask wins over the session
    flavour — "hindi mai samajhao" typed in Roman is a Hindi
    (Hinglish) reply even when the session lang is English,
    and "explain in english" is English even in a Hindi
    session. Before this the explicit ask was ignored here
    and the same-example explanation came back in English."""
    q = str(question or "")
    if any("\u0900" <= ch <= "\u097f" for ch in q):
        return "hindi"
    low = q.lower()
    if re.search(r"\benglish\b", low):
        return "en"
    if re.search(r"\b(hindi|hinglish)\b", low):
        return "hinglish"
    if (lang or "") == "hi":
        return "hinglish"
    return "en"


def _split_step(step):
    """Split a house step into (label, body) on its first ': '
    when the head is a short action label ("Divide both sides by
    3") and the tail carries the working. Else (None, step)."""
    if ": " in step:
        label, body = step.split(": ", 1)
        if 0 < len(label) <= 70 and not any(
                ch in label for ch in "=<>±") and body.strip():
            return label.strip(), body.strip()
    return None, step.strip()


def _num(text):
    m = re.search(r"\d+(?:\.\d+)?", text or "")
    return m.group(0) if m else None


def _why_lines(label, body, style):
    """(why_line, tiny_example_op) derived from the step's own
    label/body — deterministic templates per action family."""
    low = ((label or "") + " " + body).lower()
    n = _num(label or "") or _num(body)
    if "divide" in low and "both sides" in low:
        d = _num(label or "") or "?"
        return ({"en": f"Why: we want the unknown alone on one "
                       f"side. It was multiplied by {d}, so we "
                       f"divide BOTH sides by {d} — the opposite "
                       f"operation cancels the multiplication, and "
                       f"doing it to both sides keeps the equation "
                       f"balanced.",
                 "hinglish": f"Kyun: hume unknown ko ek taraf "
                             f"akela karna hai. Uske saath {d} se "
                             f"guna tha, isliye DONO taraf {d} se "
                             f"bhaag diya — ulta operation guna ko "
                             f"kaat deta hai, aur dono taraf karne "
                             f"se equation balance rehta hai.",
                 "hindi": f"क्यों: हमें अज्ञात को एक तरफ अकेला "
                          f"करना है। उसके साथ {d} से गुणा था, "
                          f"इसलिए दोनों तरफ {d} से भाग दिया — "
                          f"उल्टा operation गुणा को काट देता है, "
                          f"और दोनों तरफ करने से समीकरण संतुलित "
                          f"रहता है।"}[style], "divide")
    if ("add" in low or "subtract" in low or "minus" in low) \
            and "both sides" in low:
        verb_en = "add" if "add" in low else "subtract"
        return ({"en": f"Why: whatever we {verb_en} on one side "
                       f"must be done on the other side too — "
                       f"that is what keeps an equation balanced "
                       f"while we move the extra number away from "
                       f"the unknown.",
                 "hinglish": "Kyun: equation me ek taraf jo "
                             "karte hai, wahi dusri taraf bhi "
                             "karna padta hai — isi se equation "
                             "balance rehta hai, aur extra number "
                             "unknown se alag ho jata hai.",
                 "hindi": "क्यों: समीकरण में एक तरफ जो करते हैं, "
                          "वही दूसरी तरफ भी करना पड़ता है — इसी "
                          "से समीकरण संतुलित रहता है, और अतिरिक्त "
                          "संख्या अज्ञात से अलग हो जाती है।"}[style],
                "add" if verb_en == "add" else "subtract")
    if "one side" in low or "bring" in low or "collect" in low:
        return ({"en": "Why: an equation is easiest to finish "
                       "when all the unknown terms sit on one "
                       "side and the plain numbers on the other — "
                       "this step just gathers them.",
                 "hinglish": "Kyun: equation tab aasan hota hai "
                             "jab saare unknown wale terms ek "
                             "taraf aur plain numbers dusri taraf "
                             "aa jaye — is step me bas wahi ikattha "
                             "kiya gaya hai.",
                 "hindi": "क्यों: समीकरण तब आसान होता है जब "
                          "सारे अज्ञात वाले पद एक तरफ और साधारण "
                          "संख्याएँ दूसरी तरफ आ जाएँ — इस चरण में "
                          "बस वही इकट्ठा किया गया है।"}[style], None)
    if low.startswith("let ") or (label and label.lower()
                                   .startswith("let ")):
        return ({"en": "Why: this line only gives a short name "
                       "(like x) to the unknown thing we have to "
                       "find, so the maths after it stays short "
                       "and clear. No calculation happens here.",
                 "hinglish": "Kyun: is line me sirf jis cheez ko "
                             "dhoondhna hai use ek chhota naam "
                             "(jaise x) diya gaya hai, taaki aage "
                             "ka maths chhota aur saaf rahe. Yahan "
                             "koi calculation nahi hota.",
                 "hindi": "क्यों: इस पंक्ति में सिर्फ जिस चीज़ "
                          "को ढूँढना है उसे एक छोटा नाम (जैसे x) "
                          "दिया गया है, ताकि आगे का गणित छोटा और "
                          "साफ़ रहे। यहाँ कोई गणना नहीं होती।"
                 }[style], None)
    if "formula" in low or "area =" in low or "perimeter =" in low \
            or "volume =" in low:
        return ({"en": "Why: this step puts the question's "
                       "numbers into the standard formula — the "
                       "formula is fixed, only the numbers come "
                       "from the question.",
                 "hinglish": "Kyun: is step me sawal ke numbers "
                             "ko standard formula me rakha gaya "
                             "hai — formula fixed hota hai, sirf "
                             "numbers sawal se aate hai.",
                 "hindi": "क्यों: इस चरण में सवाल की संख्याओं "
                          "को मानक सूत्र में रखा गया है — सूत्र "
                          "निश्चित होता है, सिर्फ संख्याएँ सवाल "
                          "से आती हैं।"}[style], None)
    # Plain arithmetic body "a <op> b = c": verify the move with
    # its own reverse check for division.
    m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*(÷|/)\s*(\d+(?:\.\d+)?)"
                 r"\s*=\s*(\d+(?:\.\d+)?)\s*$", body)
    if m:
        a, b, c = m.group(1), m.group(3), m.group(4)
        return ({"en": f"Why: {a} ÷ {b} asks 'how many times "
                       f"does {b} fit into {a}?' Check it "
                       f"backwards: {b} × {c} = {a}, so "
                       f"{a} ÷ {b} = {c} is right.",
                 "hinglish": f"Kyun: {a} ÷ {b} ka matlab hai "
                             f"'{a} me {b} kitni baar aata hai?' "
                             f"Ulta check karo: {b} × {c} = {a}, "
                             f"isliye {a} ÷ {b} = {c} sahi hai.",
                 "hindi": f"क्यों: {a} ÷ {b} का मतलब है '{a} "
                          f"में {b} कितनी बार आता है?' उल्टा "
                          f"जाँचो: {b} × {c} = {a}, इसलिए "
                          f"{a} ÷ {b} = {c} सही है।"}[style],
                "divide")
    return (_T["generic_why"][style], None)


def _dominant_op(body):
    low = str(body).lower()
    for op, marks in _OP_MARKS.items():
        if any(mark in low for mark in marks):
            return op
    return None


# ------------------------------------------------------------------ #
# Wave 377: product-rule follow-up on the SAME example.
#
# Live failure: "Differentiate x^2 sin x" -> "hindi mai
# samajhao" explained only the last line generically and
# added a "Chhota example: 3 × 4 = 12" multiplication card —
# the product rule itself was never explained, the English
# step was quoted back, and "isi example ko hindi mai
# samjhao" / "product rule hindi mai samjhao" were not even
# claimed as follow-ups. The previous answer's own example
# is recovered from its first step, split into its two
# factors u and v, differentiated, and VERIFIED against the
# stored final answer before anything is served; on any
# doubt this returns None and the ordinary step path runs.
# ------------------------------------------------------------------ #

_PRODUCT_ASK_RE = re.compile(
    r"product\s*rule|प्रोडक्ट|गुणन\s*नियम|guna\s+niyam",
    re.IGNORECASE)


def _split_top_factors(expr):
    """Split "x^2·sin(x)" / "(x+1)·(x+2)" on top-level
    multiplication signs only."""
    parts, depth, cur = [], 0, ""
    for ch in str(expr):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if depth == 0 and ch in "·*":
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    parts.append(cur.strip())
    return [p for p in parts if p]


def _product_rule_lines(prev_result, style):
    """Same-example product-rule explanation lines, or None
    when the previous answer is not a verified product
    derivative."""
    steps = working_steps(prev_result)
    expr_s = None
    for step in steps:
        m = re.search(
            r"[Dd]ifferentiate\s+(.+?)\s+with respect to",
            step) or re.search(
            r"derivative of\s+(.+?)\s+(?:term by term|with "
            r"respect to)", step)
        if m:
            expr_s = m.group(1).strip()
            break
    if not expr_s:
        return None
    factors = _split_top_factors(expr_s)
    if len(factors) < 2:
        return None
    u_s, v_s = factors[0], "·".join(factors[1:])
    try:
        import sympy as sp
        from solver.expression_parser import fmt, \
            parse_expression
        x = sp.symbols("x")

        def _parse(s):
            e = parse_expression(s.replace("·", "*"))
            return e.subs(sp.symbols("e"), sp.E)

        u, v = _parse(u_s), _parse(v_s)
        if u.is_number or v.is_number:
            return None  # constant multiple, not product rule
        du, dv = sp.diff(u, x), sp.diff(v, x)
        total = sp.expand(u * dv + v * du)
        answer_s = str(prev_result.get("answer") or "").strip()
        if answer_s:
            if sp.simplify(total - _parse(answer_s)) != 0:
                return None
        u_d, v_d = fmt(u), fmt(v)
        du_d, dv_d = fmt(du), fmt(dv)
        total_d = fmt(total)
        expr_d = f"{u_d}·{v_d}"
        first_d = fmt(sp.expand(u * dv))
        second_d = fmt(sp.expand(v * du))
    except Exception:
        return None
    if style == "hindi":
        return [
            f"यही उदाहरण लेते हैं: {expr_d} — यह दो "
            f"functions का गुणा है, इसलिए यहाँ product "
            f"rule (गुणन नियम) लगेगा।",
            "Product rule: d/dx(u·v) = u·v' + v·u' — "
            "पहले एक को वैसा ही रखो और दूसरे का "
            "derivative लो, फिर उल्टा करो, और दोनों "
            "जोड़ दो।",
            f"यहाँ u = {u_d} और v = {v_d} है, इसलिए "
            f"u' = {du_d} और v' = {dv_d}।",
            f"अब नियम लगाओ: {u_d}·({dv_d}) + "
            f"{v_d}·({du_d}) = {first_d} + {second_d} "
            f"= {total_d}।",
            "यही अंतिम उत्तर है — product rule में "
            "दोनों हिस्से आते हैं, सिर्फ एक का "
            "derivative नहीं।",
        ]
    if style == "hinglish":
        return [
            f"Yahi example lete hain: {expr_d} — ye do "
            f"functions ka guna hai, isliye yahan product "
            f"rule lagega.",
            "Product rule: d/dx(u·v) = u·v' + v·u' — "
            "pehle ek ko waisa hi rakho aur dusre ka "
            "derivative lo, phir ulta karo, aur dono "
            "jod do.",
            f"Yahan u = {u_d} aur v = {v_d} hai, isliye "
            f"u' = {du_d} aur v' = {dv_d}.",
            f"Ab rule lagao: {u_d}·({dv_d}) + "
            f"{v_d}·({du_d}) = {first_d} + {second_d} "
            f"= {total_d}.",
            "Yahi final answer hai — product rule me "
            "dono hisse aate hain, sirf ek ka "
            "derivative nahi.",
        ]
    return [
        f"Take the same example: {expr_d} — it is a "
        f"product of two functions, so the product rule "
        f"applies here.",
        "Product rule: d/dx(u·v) = u·v' + v·u' — keep "
        "one factor as it is and differentiate the other, "
        "then swap, and add the two parts.",
        f"Here u = {u_d} and v = {v_d}, so u' = {du_d} "
        f"and v' = {dv_d}.",
        f"Apply the rule: {u_d}·({dv_d}) + "
        f"{v_d}·({du_d}) = {first_d} + {second_d} "
        f"= {total_d}.",
        "That is the final answer — the product rule "
        "needs both parts, not just one derivative.",
    ]


def _find_op_step(steps, op_hint):
    op, number = op_hint
    marks = _OP_MARKS.get(op, ())
    for i, step in enumerate(steps):
        if number and number not in step:
            continue
        if any(mark in step.lower() for mark in marks):
            return i
    for i, step in enumerate(steps):
        if number and number in step:
            return i
    return None



def build_doubt_response(question, ref, prev_result, lang=None,
                         last_step=None):
    """Build the step-explanation result for a follow-up.

    Returns (result_dict, step_index) or None when there is
    nothing honest to explain — the caller then falls through to
    the normal solve path (honest one-liner), never an invented
    step."""
    if ref is None or not eligible_result(prev_result):
        return None
    steps = working_steps(prev_result)
    total = len(steps)

    # Wave 377: an unspecified / same-example / language-
    # switch / named-rule follow-up on a product derivative
    # explains the product rule on THAT example, in the
    # asked language — not the last line plus a generic
    # 3 × 4 card. An explicit step number keeps the pinned
    # step path below. A named product-rule ask whose
    # previous answer is NOT a product derivative returns
    # None, so the fresh concept layer serves it instead of
    # explaining the wrong context.
    if ref.get("index") is None and not ref.get("op_hint") \
            and ref.get("relative") not in ("next", "prev"):
        _style377 = style_for(question, lang)
        _prod_lines = _product_rule_lines(prev_result,
                                          _style377)
        if _prod_lines is not None:
            return ({
                "type": "doubt",
                "op": "explain_step",
                "steps": _prod_lines,
                "answer": str(
                    prev_result.get("answer") or "").strip(),
                "doubt": True,
                "step_number": total,
                "of_steps": total,
            }, total - 1)
        if _PRODUCT_ASK_RE.search(str(question or "")):
            return None

    index = ref.get("index")
    if index is None and ref.get("op_hint"):
        index = _find_op_step(steps, ref["op_hint"])
        if index is None:
            return None
    if index is None and ref.get("relative") == "next":
        base = last_step if isinstance(last_step, int) else -1
        index = base + 1
    if index is None and ref.get("relative") == "prev":
        base = last_step if isinstance(last_step, int) else total
        index = base - 1
    if index is None:
        # "last" relative, or unspecified -> the last working step.
        index = total - 1
    if index < 0 or index >= total:
        return None

    step = steps[index]
    prev = steps[index - 1] if index > 0 else None
    style = style_for(question, lang)
    label, body = _split_step(step)

    lines = [_T["this_step"][style].format(n=index + 1, step=step)]
    if prev:
        lines.append(_T["prev_was"][style].format(prev=prev))
    why, why_op = _why_lines(label, body, style)
    # Wave 235: step_explain.py (vendored Blackbox deliverable)
    # genuinely beats the generic why-line for exactly ONE
    # operation on this app's real step shapes —
    # "square_expanded" ("(x + 3)^2" -> "x^2 + 6x + 9"), where
    # _why_lines can only say "one small move further". Its
    # other detectors misfire on house steps (see the vendoring
    # note in step_explain.py), so ONLY square_expanded is
    # accepted, and only in the styles it speaks (en /
    # hinglish; Devanagari keeps the existing lines). The
    # first two explanation lines are used; the third merely
    # restates prev -> curr, already shown above.
    _se_lines = None
    if prev and style in ("en", "hinglish"):
        try:
            from step_explain import build_step_explanation
            _se = build_step_explanation(
                "", steps, index + 1,
                lang="hi" if style == "hinglish" else "en")
        except Exception:
            _se = None
        if _se and _se.get("operation") == "square_expanded":
            _se_lines = _se["explanation"][:2]
    if _se_lines:
        lines.extend(_se_lines)
        why_op = None
    else:
        lines.append(why)
    # A tiny canonical example for the operation — unless the why
    # line already IS a concrete numeric check (the a÷b=c case).
    tiny_op = why_op or _dominant_op(body)
    if tiny_op and "backwards" not in why and "Ulta check" not in why \
            and "जाँचो" not in why:
        lines.append(_TINY_EXAMPLE[tiny_op][style])
    if index < total - 1:
        lines.append(_T["offer_next"][style])
    else:
        lines.append(_T["was_last"][style])

    result = {
        "type": "doubt",
        "op": "explain_step",
        "steps": lines,
        # Wave 370: the card's Answer must be the COMPLETE
        # final answer, never a mid-working step body
        # ("Answer: 3·x = 15" read as a finished, wrong
        # answer). The step body itself is quoted in lines.
        "answer": str(prev_result.get("answer") or "").strip()
                  or body,
        "doubt": True,
        "step_number": index + 1,
        "of_steps": total,
    }
    return result, index
