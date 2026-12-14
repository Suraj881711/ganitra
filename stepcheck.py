"""Wave 85: the step checker — "meri galti kahan hai".

A student pastes a question AND their own worked solution into
the chat; Ganitra checks the working against its own solved
steps and replies like a kind teacher: the first step that goes
wrong (quoted), what that step should be, and the full correct
solution. If every step is right, it says so plainly.

INPUT CONTRACT (the light convention, documented for students
in the reply style itself): the chat message is

    <the question>
    my solution:
    <one working step per line>
    <one working step per line>

The marker line may be any of: "my solution:", "my working:",
"my steps:", "mera solution:", "meri solution:", "mera hal:",
"मेरा हल:", "मेरा solution:", "solution:" — followed by the
working lines. Steps may also be separated by "->" / "→" / ";"
when they arrive on one line.

DESIGN — validate steps on their own logic, never by diffing
against the reference method's text:

* Equations (linear/quadratic): an equation step follows from
  the previous one iff the two (lhs - rhs) differences are
  PROPORTIONAL by a non-zero constant — the exact invariant of
  every legal move (add/subtract the same thing both sides,
  multiply/divide both sides, move a term across). A different
  but valid method therefore passes untouched; the first
  non-proportional step is the first real mistake.
* Simplify/expand chains: each expression must be EQUIVALENT
  to the previous one (sympy simplify(a - b) == 0).
* Arithmetic / percentages / applied numeric problems: every
  "expr = value" claim inside a line is checked numerically;
  a wrong claim is the mistake. The final value is compared
  with the reference answer. Wave 231 (BUG-006) widened this
  claims mode to number theory (HCF/LCM), statistics
  (mean/median), geometry mensuration, sequences and junior
  fraction-of — ONLY when the reference answer is exactly
  one numeric value (_single_ref_value): two-value answers
  ("HCF = 6, LCM = 36") and verdicts stay out of scope, and
  unit conversion stays out on purpose (its correct lines
  equate unequal numbers).

Only flag a step when the maths SAYS it is wrong: lines that
cannot be parsed (labels, Hindi text, annotations) are skipped,
never accused. A question family the checker cannot evaluate
(trig, geometry, calculus...) gets an honest "can't check this
type yet" reply PLUS the correct solution — never silence and
never a fake check.

SCOPE v1: arithmetic, linear/quadratic equations,
simplification, percentages (incl. discount/profit-style
applied questions whose answers are numeric).

The hook is strictly gated (marker + a reference solve + at
least one checkable working line); anything else returns None
and the normal solve flow is byte-for-byte untouched, so a
gibberish message still earns the Wave 67 one-line not-found.
"""
import re

from langdetect_local import normalize_hinglish_text

import sympy as sp

from fallback import _flavour
from i18n import solve_failed
from solver.expression_parser import fmt, fmt_num, parse_expression
from solver.router import solve_question


# ---------------------------------------------------------------------------
# The marker convention
# ---------------------------------------------------------------------------

_MARKER_RE = re.compile(
    r"(my\s+solution|my\s+working|my\s+steps|mera\s+solution|"
    r"meri\s+solution|mera\s+hal|मेरा\s+हल|मेरा\s+solution|"
    r"मेरी\s+working|solution)\s*[:\-–—]\s*",
    re.I,
)

_QUESTION_TAIL_JUNK = re.compile(
    r"(?i)[\s,;]*(please\s+)?(check|galti\s+batao|check\s+karo)\s*$")


def _split_message(text):
    """(question, [working lines]) or None when the message is
    not a step-check request at all."""
    m = _MARKER_RE.search(str(text or ""))
    if not m:
        return None
    question = str(text)[:m.start()]
    work = str(text)[m.end():]
    question = _QUESTION_TAIL_JUNK.sub("", question.strip())
    question = re.sub(r"\s+", " ", question).strip(" :,-")
    if not question:
        return None
    lines = [ln.strip() for ln in work.splitlines()]
    lines = [ln for ln in lines if ln]
    if len(lines) < 2:
        # One physical line: steps may be chained with arrows
        # or semicolons instead of newlines.
        if lines:
            parts = re.split(r"→|->|;", lines[0])
            parts = [p.strip() for p in parts if p.strip()]
            if len(parts) >= 2:
                lines = parts
    if len(lines) < 2:
        return None
    return question, lines


# ---------------------------------------------------------------------------
# Feedback strings — kind teacher, in the question's flavour
# ---------------------------------------------------------------------------

_STR = {
    "en": {
        "checked": "I checked your solution step by step.",
        "first_wrong": "The very first step already goes wrong: "
                       "\"{line}\"",
        "upto": "Your steps are correct up to step {k}.",
        "wrong": "Step {k} is where it first goes wrong: \"{line}\"",
        "should": "That step should be: {s}",
        "not_follow": "That step does not follow from the step "
                      "before it — look at that line once more.",
        "full": "Here is the full correct solution:",
        "all_ok": "Every step is correct — very well done!",
        "diff_method": "Your method is different from mine, but "
                       "every step is valid and the answer is "
                       "right.",
        "incomplete": "Every step you have written is correct "
                      "so far, but the solution is not finished "
                      "yet.",
        "incomplete_root": "One more root is still missing.",
        "no_final": "I could not spot a final answer in your "
                    "steps, but every step you wrote checks out.",
        "oos": "I can't check steps for this type of question "
               "yet — but here is the correct solution:",
    },
    "roman": {
        "checked": "Maine tumhara solution step by step check kiya.",
        "first_wrong": "Pehla step hi galat ho gaya hai: \"{line}\"",
        "upto": "Step {k} tak tumhare saare step sahi hai.",
        "wrong": "Pehli galti step {k} par hai: \"{line}\"",
        "should": "Ye step aisa hona chahiye tha: {s}",
        "not_follow": "Ye step pichhle step se nahi banta — is "
                      "line ko ek baar phir dekho.",
        "full": "Ye raha poora sahi solution:",
        "all_ok": "Har step sahi hai — bahut badhiya!",
        "diff_method": "Tumhara tareeka mere tareeke se alag hai, "
                       "par har step sahi hai aur jawab bhi sahi "
                       "hai.",
        "incomplete": "Abhi tak ke saare step sahi hai, par "
                      "solution abhi poora nahi hua.",
        "incomplete_root": "Ek root abhi aur bacha hai.",
        "no_final": "Tumhare steps me final jawab saaf nahi mila, "
                    "par jo steps likhe hai wo sab sahi hai.",
        "oos": "Is type ke sawal ke steps main abhi check nahi "
               "kar sakta — par ye raha sahi solution:",
    },
    "dev": {
        "checked": "मैंने तुम्हारा हल ध्यान से जाँचा।",
        "first_wrong": "पहला चरण ही गलत हो गया है: \"{line}\"",
        "upto": "चरण {k} तक तुम्हारे सारे चरण सही हैं।",
        "wrong": "पहली गलती चरण {k} पर है: \"{line}\"",
        "should": "यह चरण ऐसा होना चाहिए था: {s}",
        "not_follow": "यह चरण पिछले चरण से नहीं बनता — इस पंक्ति "
                      "को एक बार फिर देखो।",
        "full": "यह रहा पूरा सही हल:",
        "all_ok": "हर चरण सही है — बहुत बढ़िया!",
        "diff_method": "तुम्हारा तरीका मेरे तरीके से अलग है, पर "
                       "हर चरण सही है और उत्तर भी सही है।",
        "incomplete": "अभी तक के सारे चरण सही हैं, पर हल अभी "
                      "पूरा नहीं हुआ।",
        "incomplete_root": "एक मूल (root) अभी और बचा है।",
        "no_final": "तुम्हारे चरणों में अंतिम उत्तर साफ़ नहीं "
                    "मिला, पर जो चरण लिखे हैं वे सब सही हैं।",
        "oos": "इस तरह के सवाल के चरण मैं अभी जाँच नहीं सकता — "
               "पर यह रहा सही हल:",
    },
    "bn": {
        "checked": "আমি তোমার সমাধানের প্রতিটি ধাপ যাচাই করেছি।",
        "first_wrong": "প্রথম ধাপেই ভুল হয়েছে: \"{line}\"",
        "upto": "{k} নম্বর ধাপ পর্যন্ত তোমার সব ধাপ সঠিক।",
        "wrong": "{k} নম্বর ধাপে প্রথম ভুল হয়েছে: \"{line}\"",
        "should": "সেই ধাপটি হওয়া উচিত: {s}",
        "not_follow": "এই ধাপটি আগের ধাপ থেকে পাওয়া যায় না — লাইনটি আবার দেখো।",
        "full": "এখানে সম্পূর্ণ সঠিক সমাধান:",
        "all_ok": "সব ধাপ সঠিক — খুব ভালো করেছ!",
        "diff_method": "তোমার পদ্ধতি আমার পদ্ধতি থেকে আলাদা, কিন্তু সব ধাপ সঠিক এবং উত্তরও সঠিক।",
        "incomplete": "এখন পর্যন্ত লেখা সব ধাপ সঠিক, কিন্তু সমাধান এখনও শেষ হয়নি।",
        "incomplete_root": "আরও একটি root বাকি আছে।",
        "no_final": "তোমার ধাপে চূড়ান্ত উত্তরটি খুঁজে পাইনি, তবে লেখা সব ধাপ সঠিক।",
        "oos": "এই ধরনের প্রশ্নের ধাপ আমি এখনও যাচাই করতে পারি না — তবে সঠিক সমাধানটি এখানে:",
    },
    "mr": {
        "checked": "मी तुझ्या उत्तरातील प्रत्येक पायरी तपासली आहे.",
        "first_wrong": "पहिल्याच पायरीत चूक झाली आहे: \"{line}\"",
        "upto": "{k} व्या पायरीपर्यंत तुझ्या सर्व पायऱ्या बरोबर आहेत.",
        "wrong": "पहिली चूक {k} व्या पायरीत आहे: \"{line}\"",
        "should": "ती पायरी अशी असायला हवी: {s}",
        "not_follow": "ही पायरी आधीच्या पायरीतून येत नाही — ती ओळ पुन्हा तपास.",
        "full": "ही संपूर्ण योग्य सोडवणूक:",
        "all_ok": "सर्व पायऱ्या बरोबर आहेत — खूप छान!",
        "diff_method": "तुझी पद्धत माझ्यापेक्षा वेगळी आहे, पण प्रत्येक पायरी वैध आहे आणि उत्तरही बरोबर आहे.",
        "incomplete": "आतापर्यंत लिहिलेल्या सर्व पायऱ्या बरोबर आहेत, पण सोडवणूक अजून पूर्ण झालेली नाही.",
        "incomplete_root": "आणखी एक root बाकी आहे.",
        "no_final": "तुझ्या पायऱ्यांत अंतिम उत्तर दिसले नाही, पण लिहिलेल्या सर्व पायऱ्या बरोबर आहेत.",
        "oos": "या प्रकारच्या प्रश्नाच्या पायऱ्या मी अजून तपासू शकत नाही — पण योग्य सोडवणूक येथे आहे:",
    },
    "ta": {
        "checked": "உங்கள் தீர்வின் ஒவ்வொரு படியையும் சரிபார்த்தேன்.",
        "first_wrong": "முதல் படியிலேயே தவறு உள்ளது: \"{line}\"",
        "upto": "{k}-ஆம் படி வரை உங்கள் எல்லா படிகளும் சரியாக உள்ளன.",
        "wrong": "{k}-ஆம் படியில்தான் முதல் தவறு உள்ளது: \"{line}\"",
        "should": "அந்தப் படி இவ்வாறு இருக்க வேண்டும்: {s}",
        "not_follow": "இந்தப் படி முந்தைய படியிலிருந்து வரவில்லை — அந்த வரியை மீண்டும் பாருங்கள்.",
        "full": "இதோ முழுமையான சரியான தீர்வு:",
        "all_ok": "எல்லா படிகளும் சரி — மிகவும் நன்று!",
        "diff_method": "உங்கள் முறை என்னுடைய முறையிலிருந்து வேறுபட்டது; ஆனால் எல்லா படிகளும் சரி, விடையும் சரி.",
        "incomplete": "இதுவரை எழுதிய எல்லா படிகளும் சரி, ஆனால் தீர்வு இன்னும் முடிவடையவில்லை.",
        "incomplete_root": "இன்னும் ஒரு root விடுபட்டுள்ளது.",
        "no_final": "உங்கள் படிகளில் இறுதி விடை தெளிவாக இல்லை; ஆனால் எழுதிய படிகள் அனைத்தும் சரியாக உள்ளன.",
        "oos": "இந்த வகைக் கேள்வியின் படிகளை இன்னும் சரிபார்க்க முடியாது — ஆனால் சரியான தீர்வு இதோ:",
    },
    "te": {
        "checked": "మీ పరిష్కారంలోని ప్రతి దశను తనిఖీ చేశాను.",
        "first_wrong": "మొదటి దశలోనే తప్పు ఉంది: \"{line}\"",
        "upto": "{k}వ దశ వరకు మీ అన్ని దశలూ సరైనవే.",
        "wrong": "మొదటి తప్పు {k}వ దశలో ఉంది: \"{line}\"",
        "should": "ఆ దశ ఇలా ఉండాలి: {s}",
        "not_follow": "ఈ దశ మునుపటి దశ నుంచి రావడం లేదు — ఆ పంక్తిని మరోసారి చూడండి.",
        "full": "ఇదిగో పూర్తి సరైన పరిష్కారం:",
        "all_ok": "అన్ని దశలూ సరైనవే — చాలా బాగా చేశారు!",
        "diff_method": "మీ పద్ధతి నా పద్ధతికి భిన్నంగా ఉంది, కానీ ప్రతి దశ సరైనదే మరియు జవాబు కూడా సరైనదే.",
        "incomplete": "ఇప్పటివరకు రాసిన అన్ని దశలూ సరైనవే, కానీ పరిష్కారం ఇంకా పూర్తికాలేదు.",
        "incomplete_root": "ఇంకా ఒక root మిగిలి ఉంది.",
        "no_final": "మీ దశల్లో తుది జవాబు కనిపించలేదు, కానీ రాసిన దశలన్నీ సరైనవే.",
        "oos": "ఈ రకమైన ప్రశ్నకు దశలను ఇంకా తనిఖీ చేయలేను — అయితే సరైన పరిష్కారం ఇదిగో:",
    }
}


def _result(ref, steps, is_correct=None, mistake=None):
    """A step-check reply in the normal result shape, so every
    existing renderer (chat card, print, history) works as-is.
    Only evidence-backed mistake metadata is attached to an incorrect
    verdict; uncertain classifications remain explicitly unknown."""
    assessment = ({"correct": bool(is_correct)}
                  if isinstance(is_correct, bool) else None)
    if isinstance(assessment, dict) and isinstance(mistake, dict):
        assessment.update(mistake)
    return {
        "type": "step_check",
        "op": "check_steps",
        "answer": ref.get("answer", ""),
        "steps": steps,
        "step_check": True,
        "fallback_kind": "step_check",
        **({"_learning_assessment": assessment}
           if assessment is not None else {}),
    }


def _mistake_category(raw_line, suggestion=None):
    """Conservatively classify the first observed error from its evidence."""
    raw = _clean_line(raw_line)
    if raw.count("=") == 1:
        left, right = raw.split("=", 1)
        lhs, rhs = _try_parse(left), _try_parse(right)
        if (lhs is not None and rhs is not None
                and lhs.is_number and rhs.is_number
                and sp.simplify(lhs - rhs) != 0):
            return "calculation_error"
    if suggestion:
        # If the correction differs only in + / - operators, the strongest
        # supported explanation is a sign error, not a generic procedure error.
        compact = lambda value: re.sub(r"\s+", "", str(value))
        student_shape = re.sub(r"[+-]", "#", compact(raw))
        correct_shape = re.sub(r"[+-]", "#", compact(suggestion))
        if student_shape == correct_shape and compact(raw) != compact(suggestion):
            return "sign_error"
        if re.search(r"\b(?:formula|area|perimeter|volume|interest)\b",
                     raw, re.I):
            return "formula_error"
        return "procedural_error"
    if re.search(r"\b(?:assumed|confused|thought|means|formula|rule)\b",
                 raw, re.I):
        return "conceptual_error"
    return "unknown"


_CAUSE_EXPLANATIONS = {
    "en": {
        "calculation_error": "The arithmetic on this line does not balance.",
        "sign_error": "A term's sign changed incorrectly while moving across the equals sign.",
        "formula_error": "The formula used does not match the quantity asked for.",
        "conceptual_error": "The meaning of the rule needs another look.",
        "procedural_error": "This transformation does not follow from the previous line.",
    },
    "roman": {
        "calculation_error": "Is line ka hisaab match nahi ho raha.",
        "sign_error": "Equals ke doosri taraf le jaate waqt term ka sign galat badla hai.",
        "formula_error": "Lagaya gaya formula question mein poochhi gayi quantity ke liye sahi nahi hai.",
        "conceptual_error": "Is rule ka concept ek baar phir samajhne ki zaroorat hai.",
        "procedural_error": "Ye badlav pichhli line se mathematically follow nahi hota.",
    },
    "dev": {
        "calculation_error": "इस पंक्ति की गणना सही नहीं है।",
        "sign_error": "बराबर के दूसरी ओर पद ले जाते समय उसका चिह्न गलत बदला है।",
        "formula_error": "लगाया गया सूत्र प्रश्न में पूछी गई राशि के लिए सही नहीं है।",
        "conceptual_error": "इस नियम की अवधारणा को एक बार फिर समझने की ज़रूरत है।",
        "procedural_error": "यह बदलाव पिछली पंक्ति से गणितीय रूप से नहीं निकलता।",
    },
    "bn": {
        "calculation_error": "এই লাইনের হিসাব মিলছে না।",
        "sign_error": "সমীকরণের অন্য পাশে নেওয়ার সময় চিহ্নটি ভুল বদলেছে।",
        "formula_error": "ব্যবহৃত সূত্রটি প্রশ্নে চাওয়া রাশির জন্য সঠিক নয়।",
        "conceptual_error": "নিয়মটির ধারণাটি আরেকবার বোঝা দরকার।",
        "procedural_error": "এই ধাপটি আগের লাইন থেকে গাণিতিকভাবে আসে না।",
    },
    "mr": {
        "calculation_error": "या ओळीतील गणना जुळत नाही.",
        "sign_error": "पद दुसऱ्या बाजूला नेताना त्याचे चिन्ह चुकीचे बदलले आहे.",
        "formula_error": "वापरलेले सूत्र विचारलेल्या राशीसाठी योग्य नाही.",
        "conceptual_error": "या नियमाची संकल्पना पुन्हा समजून घेण्याची गरज आहे.",
        "procedural_error": "ही कृती मागील ओळीतून गणिती दृष्ट्या सिद्ध होत नाही.",
    },
    "ta": {
        "calculation_error": "இந்த வரியின் கணக்கு பொருந்தவில்லை.",
        "sign_error": "சமன்பாட்டின் மறுபக்கத்திற்கு மாற்றும்போது குறி தவறாக மாறியுள்ளது.",
        "formula_error": "பயன்படுத்திய சூத்திரம் கேட்கப்பட்ட அளவுக்குப் பொருந்தவில்லை.",
        "conceptual_error": "இந்த விதியின் கருத்தை மீண்டும் புரிந்துகொள்ள வேண்டும்.",
        "procedural_error": "இந்த மாற்றம் முந்தைய வரியிலிருந்து கணிதரீதியாக வரவில்லை.",
    },
    "te": {
        "calculation_error": "ఈ వరుసలోని లెక్క సరిపోలడం లేదు.",
        "sign_error": "సమీకరణం అవతలి వైపుకు మార్చేటప్పుడు గుర్తు తప్పుగా మారింది.",
        "formula_error": "ఉపయోగించిన సూత్రం అడిగిన పరిమాణానికి సరిపోలడం లేదు.",
        "conceptual_error": "ఈ నియమంలోని భావనను మరోసారి అర్థం చేసుకోవాలి.",
        "procedural_error": "ఈ మార్పు ముందు వరుస నుంచి గణితపరంగా రావడం లేదు.",
    },
}


def _mistake_metadata(raw_line, suggestion=None, lineno=None,
                      category=None):
    return {
        "mistake_type": category or _mistake_category(raw_line, suggestion),
        "first_wrong_step": max(1, int(lineno or 1)),
        "student_step": str(raw_line or "")[:300],
        "corrected_step": str(suggestion or "")[:300],
    }


# ---------------------------------------------------------------------------
# Parsing helpers
# ---------------------------------------------------------------------------

def _clean_line(line):
    t = str(line or "").strip().strip('"').strip()
    t = re.sub(r"(?i)^step\s*\d+\s*[:\.\)]\s*", "", t)
    t = re.sub(r"^चरण\s*\d+\s*[:\.\)]\s*", "", t)
    t = re.sub(r"^(=>|→|->)\s*", "", t)
    t = re.sub(r"(?i)^(ans|answer|उत्तर)\s*[:\-]\s*", "", t)
    return t.strip()


_FUNC_NAMES = ("sin", "cos", "tan", "cot", "sec", "csc", "sqrt",
               "log", "ln", "exp", "pi", "asin", "acos", "atan", "sinh",
               "cosh", "tanh", "abs")


def _maths_only(text):
    """True when every Latin letter-run in the text is a single
    letter (a variable) or a known function name. Without this
    guard SymPy parses ordinary words as letter products —
    "Solve 2x + 3" becomes S*o*l*v*e*2*x + 3 and poisons every
    extraction downstream."""
    t = str(text or "")
    for name in _FUNC_NAMES:
        t = re.sub(rf"\b{name}\b", " ", t)
    return all(len(run) <= 1 for run in re.findall(r"[A-Za-z]+", t))


def _try_parse(text):
    """Parse maths text to a SymPy Expr, or None. Relations,
    tuples and booleans are not expressions. A parse whose
    free symbols are not single ASCII letters is word soup
    (SymPy happily turns "11 हल करो" into 11*क*र*ल*ह*ो) and
    is rejected too."""
    if not _maths_only(text):
        return None
    try:
        e = parse_expression(text)
    except Exception:
        return None
    if not isinstance(e, sp.Expr):
        return None
    for s in e.free_symbols:
        if not (len(s.name) == 1 and s.name.isascii()
                and s.name.isalpha()):
            return None
    return e


def _trim_to_expr(text, from_left):
    """Longest token-trimmed slice of `text` that parses —
    pulls the maths out of "Solve the equation 2x + 3" /
    "11 hai to" style surroundings."""
    tokens = str(text or "").split()
    for k in range(len(tokens)):
        cand = " ".join(tokens[k:] if from_left
                        else tokens[:len(tokens) - k])
        e = _try_parse(cand)
        if e is not None:
            return e
    return None


def _extract_equation(text):
    """(lhs, rhs, var) for a single-variable equation inside
    the question text, or None."""
    if str(text).count("=") != 1:
        return None
    lhs_t, rhs_t = str(text).split("=", 1)
    lhs = _trim_to_expr(lhs_t, from_left=True)
    rhs = _trim_to_expr(rhs_t, from_left=False)
    if lhs is None or rhs is None:
        return None
    symbols = (lhs - rhs).free_symbols
    if len(symbols) != 1:
        return None
    return lhs, rhs, next(iter(symbols))


def _extract_expression(text):
    e = _try_parse(text)
    if e is not None:
        return e
    e = _trim_to_expr(text, from_left=True)
    if e is not None:
        return e
    return _trim_to_expr(text, from_left=False)


def _parse_eq_line(line):
    """(lhs, rhs) when the line is one clean equation."""
    if line.count("=") != 1:
        return None
    if any(s in line for s in (">=", "<=", "==", "!=")):
        return None
    l, r = line.split("=", 1)
    le, re_ = _try_parse(l), _try_parse(r)
    if le is None or re_ is None:
        return None
    return le, re_


# ---------------------------------------------------------------------------
# Equation-mode maths
# ---------------------------------------------------------------------------

def _proportional(d1, d2, var):
    """True iff d1 = c * d2 for a non-zero constant c — the
    invariant of every legal equation move."""
    d1, d2 = sp.expand(d1), sp.expand(d2)
    if d1 == 0 or d2 == 0:
        return False
    try:
        p1, p2 = sp.Poly(d1, var), sp.Poly(d2, var)
    except Exception:
        ratio = sp.simplify(d1 / d2)
        return ratio != 0 and var not in ratio.free_symbols
    a, b = p1.as_dict(), p2.as_dict()
    if set(a) != set(b):
        return False
    ratios = {sp.simplify(a[k] / b[k]) for k in b}
    return len(ratios) == 1 and ratios.pop() != 0


def _divides(big, small, var):
    """True iff `small` is a polynomial factor of `big`."""
    return _quotient(big, small, var) is not None


def _quotient(big, small, var):
    """big / small as a polynomial, or None when `small` is
    not a polynomial factor of `big`."""
    try:
        q, rem = sp.div(sp.Poly(sp.expand(big), var),
                        sp.Poly(sp.expand(small), var))
        if rem == 0:
            return q.as_expr()
    except Exception:
        pass
    return None


def _same_values(values, targets):
    """Set equality of sympy numbers, exactly where possible."""
    remaining = list(targets)
    for v in values:
        hit = None
        for t in remaining:
            try:
                if sp.simplify(v - t) == 0:
                    hit = t
                    break
            except Exception:
                continue
        if hit is None:
            return False
        remaining.remove(hit)
    return not remaining


def _suggest_eq(prev_lr, stu_lr, var):
    """The corrected version of a wrong equation step, when
    the student's own move can be inferred:

    * one side scaled by c != 1, the other untouched — they
      scaled one side only; complete the scaling.
    * one side shifted/untouched pairings that amount to a
      copy slip — restore the previous equation.
    * both sides changed — infer the move (shift or scale)
      from the lhs and apply it to the rhs; keep it only if
      the result is genuinely equivalent to the previous
      equation.
    Returns (lhs, rhs) or None."""
    pl, pr = prev_lr
    sl, sr = stu_lr

    def _shift(a_old, a_new):
        d = sp.expand(a_new - a_old)
        return d if d != 0 and var not in d.free_symbols else None

    def _scale(a_old, a_new):
        if a_old == 0:
            return None
        r = sp.simplify(a_new / a_old)
        if r != 0 and r != 1 and var not in r.free_symbols:
            return r
        return None

    lhs_same = sp.expand(sl - pl) == 0
    rhs_same = sp.expand(sr - pr) == 0
    if lhs_same and rhs_same:
        return None
    if lhs_same != rhs_same:
        # Exactly one side changed. A constant SHIFT of that
        # side (11 -> 12, 8 -> 9) is most often a copy slip —
        # the correction is the previous equation itself. A
        # SCALING (2x -> x) is a half-finished operation —
        # complete it on the other side. (Testing the ratio
        # first was a bug: 9/8 is a "constant ratio" too, and
        # produced nonsense like 9x/4 = 9.)
        old, new = (pr, sr) if lhs_same else (pl, sl)
        if _shift(old, new) is not None:
            return (pl, pr)
        c = _scale(old, new)
        if c is not None:
            if lhs_same:
                return (sp.expand(pl * c), sr)
            return (sl, sp.expand(pr * c))
        return (pl, pr)
    # Both sides changed: infer from the lhs.
    d = _shift(pl, sl)
    if d is not None:
        cand = (sl, sp.expand(pr + d))
        if _proportional(sp.expand(cand[0] - cand[1]),
                         sp.expand(pl - pr), var):
            return cand
    c = _scale(pl, sl)
    if c is not None:
        cand = (sl, sp.expand(pr * c))
        if _proportional(sp.expand(cand[0] - cand[1]),
                         sp.expand(pl - pr), var):
            return cand
    # ...or from the rhs.
    d = _shift(pr, sr)
    if d is not None:
        cand = (sp.expand(pl + d), sr)
        if _proportional(sp.expand(cand[0] - cand[1]),
                         sp.expand(pl - pr), var):
            return cand
    return None


def _degree(diff, var):
    try:
        return sp.Poly(sp.expand(diff), var).degree()
    except Exception:
        return 0


def _uses_factoring(lines):
    """A product of two parenthesised groups in a working
    line — the visible signature of the factoring method."""
    return any(re.search(r"\)\s*\(", _clean_line(ln))
               for ln in lines)


# ---------------------------------------------------------------------------
# Shared reply builders
# ---------------------------------------------------------------------------

def _mistake(ref, S, lineno, raw_line, suggestion):
    steps = [S["checked"]]
    if lineno <= 1:
        steps.append(S["first_wrong"].format(line=raw_line))
    else:
        steps.append(S["upto"].format(k=lineno - 1))
        steps.append(S["wrong"].format(k=lineno, line=raw_line))
    category = _mistake_category(raw_line, suggestion)
    flavour = next((key for key, value in _STR.items() if value is S), "en")
    explanation = _CAUSE_EXPLANATIONS.get(flavour, {}).get(category)
    if explanation:
        steps.append(explanation)
    if suggestion:
        steps.append(S["should"].format(s=suggestion))
    else:
        steps.append(S["not_follow"])
    steps.append(S["full"])
    steps.extend(str(s) for s in ref.get("steps") or [])
    return _result(
        ref, steps, is_correct=False,
        mistake=_mistake_metadata(raw_line, suggestion, lineno, category))


def _all_correct(ref, S, different_method):
    steps = [S["checked"], S["all_ok"]]
    if different_method:
        steps.append(S["diff_method"])
    return _result(ref, steps, is_correct=True)


def _incomplete(ref, S, root_missing=False, no_final=False):
    steps = [S["checked"], S["incomplete"]]
    if root_missing:
        steps.append(S["incomplete_root"])
    if no_final:
        steps.append(S["no_final"])
    steps.append(S["full"])
    steps.extend(str(s) for s in ref.get("steps") or [])
    return _result(ref, steps)


def _out_of_scope(ref, S):
    steps = [S["oos"]]
    steps.extend(str(s) for s in ref.get("steps") or [])
    return _result(ref, steps)


# ---------------------------------------------------------------------------
# Mode 1: equations (linear / quadratic)
# ---------------------------------------------------------------------------

def _check_equations(question, ref, lines, S):
    extracted = _extract_equation(question)
    if extracted is None:
        return _out_of_scope(ref, S)
    lhs0, rhs0, var = extracted
    d0 = sp.expand(lhs0 - rhs0)
    try:
        roots = sp.solve(d0, var)
    except Exception:
        return _out_of_scope(ref, S)
    if not roots or any(not r.is_number for r in roots):
        return _out_of_scope(ref, S)

    # The pool of equation "threads" the student has validly
    # established. A new equation step is legal when it is
    # PROPORTIONAL to a thread (an ordinary equivalent move)
    # or DIVIDES one (splitting a factored equation into a
    # factor branch — the sibling factor joins the pool, so
    # "x - 2 = 0 ... x = 2 ... x - 3 = 0 ... x = 3" checks
    # cleanly). The pool only ever holds states derived from
    # valid steps, so consulting it can never excuse a wrong
    # step: the first line that matches no thread is the
    # first mistake.
    pool = [d0]
    prev_lr = (lhs0, rhs0)
    final_roots = None
    final_line = None
    checkable = 0

    def _accept(d):
        """Validate diff d against the pool; on success add
        d (and a sibling factor, when d split one off)."""
        for b in list(pool):
            if _proportional(d, b, var):
                pool.append(d)
                return True
        if _degree(d, var) >= 1:
            for b in list(pool):
                q = _quotient(b, d, var)
                if q is not None:
                    pool.append(d)
                    if _degree(q, var) >= 1:
                        pool.append(sp.expand(q))
                    return True
        return False

    for lineno, raw in enumerate(lines, 1):
        line = _clean_line(raw)
        if not line:
            continue
        low = line.lower()
        # "x - 2 = 0 or x - 3 = 0" / "x = 2, x = 3" branch lines.
        parts = None
        if " or " in low or " या " in line:
            parts = re.split(r"\s+or\s+|\s+या\s+", line,
                             flags=re.I)
        elif line.count("=") >= 2 and "," in line:
            parts = [p.strip() for p in line.split(",")]
        if parts and len(parts) >= 2:
            parsed = [_parse_eq_line(p) for p in parts]
            if all(p is not None for p in parsed):
                diffs = [sp.expand(a - b) for a, b in parsed]
                if any(not d.free_symbols <= {var} for d in diffs):
                    continue  # foreign symbols: not ours to judge
                checkable += 1
                if not all(_accept(d) for d in diffs):
                    return _mistake(ref, S, lineno, raw, None)
                got = set()
                for d in diffs:
                    try:
                        got.update(sp.solve(d, var))
                    except Exception:
                        pass
                if got:
                    final_roots = (final_roots or set()) | got
                    final_line = lineno
                continue
        pe = _parse_eq_line(line)
        if pe is not None:
            d = sp.expand(pe[0] - pe[1])
            if d == 0:
                continue  # identity line ("8 = 8"): no information
            if not d.free_symbols <= {var}:
                continue  # foreign symbols: not ours to judge
            checkable += 1
            # An isolated "x = value" line is a root CLAIM: it
            # can be verified directly against the original
            # equation, whatever path the student took to it.
            iso = None
            for side, other in ((pe[0], pe[1]), (pe[1], pe[0])):
                if side == var and other.is_number:
                    iso = other
            if iso is not None:
                if any(sp.simplify(iso - r) == 0 for r in roots):
                    final_roots = (final_roots or set()) | {iso}
                    final_line = lineno
                    pool.append(sp.expand(var - iso))
                    prev_lr = pe
                    continue
                sugg_text = ", ".join(
                    f"{var} = {fmt_num(r)}" for r in roots)
                return _mistake(ref, S, lineno, raw, sugg_text)
            if _accept(d):
                prev_lr = pe
                continue
            sugg = _suggest_eq(prev_lr, pe, var)
            sugg_text = None
            if sugg is not None:
                sugg_text = f"{fmt(sugg[0])} = {fmt(sugg[1])}"
            return _mistake(ref, S, lineno, raw, sugg_text)
        # A bare number as a line claims the (single) root.
        val = _try_parse(line)
        if val is not None and val.is_number \
                and not re.search(r"[a-zA-Z]", line):
            checkable += 1
            if any(sp.simplify(val - r) == 0 for r in roots):
                final_roots = {val}
                final_line = lineno
                continue
            sugg_text = None
            if len(roots) == 1:
                sugg_text = f"{var} = {fmt_num(roots[0])}"
            return _mistake(ref, S, lineno, raw, sugg_text)
        # Anything else (labels, prose, annotations): skipped.

    if checkable == 0:
        return None
    if final_roots is not None:
        if _same_values(final_roots, roots):
            ref_factoring = any(
                re.search(r"\)\s*\(", str(s))
                for s in ref.get("steps") or [])
            different = _uses_factoring(lines) and not ref_factoring
            return _all_correct(ref, S, different)
        if len(final_roots) < len(roots):
            return _incomplete(ref, S, root_missing=True)
        return _mistake(ref, S, final_line or len(lines),
                        lines[(final_line or 1) - 1], None)
    return _incomplete(ref, S)


# ---------------------------------------------------------------------------
# Mode 2: simplify / expand expression chains
# ---------------------------------------------------------------------------

def _check_expressions(question, ref, lines, S):
    e0 = _extract_expression(question)
    if e0 is None or "=" in str(question):
        return _out_of_scope(ref, S)
    ref_expr = _try_parse(str(ref.get("answer", "")).replace("·", "*"))
    if ref_expr is None:
        return _out_of_scope(ref, S)

    prev = e0
    checkable = 0
    for lineno, raw in enumerate(lines, 1):
        line = _clean_line(raw)
        if not line:
            continue
        if line.count("=") == 1:
            # A claim line: "3(x + 2) = 3x + 6". The claim
            # itself must be true. It moves the working state
            # only when one side IS the current expression —
            # a claim about a sub-expression ("3(x + 2) = 3x
            # + 6" inside a longer simplify) is a side note
            # and leaves the state alone, so a valid partial
            # step is never accused.
            l, r = line.split("=", 1)
            le, re_ = _try_parse(l), _try_parse(r)
            if le is None or re_ is None:
                continue
            checkable += 1
            if sp.simplify(le - re_) != 0:
                sugg = f"{fmt(le)} = {fmt(sp.expand(le))}"
                return _mistake(ref, S, lineno, raw, sugg)
            if sp.simplify(le - prev) == 0:
                prev = re_
            elif sp.simplify(re_ - prev) == 0:
                prev = le
            continue
        if "=" in line:
            continue
        e = _try_parse(line)
        if e is None:
            continue
        checkable += 1
        if sp.simplify(e - prev) == 0:
            prev = e
            continue
        sugg = fmt(sp.simplify(prev))
        return _mistake(ref, S, lineno, raw, sugg)
    if checkable == 0:
        return None
    if sp.simplify(prev - ref_expr) == 0:
        return _all_correct(ref, S, False)
    return _incomplete(ref, S)


# ---------------------------------------------------------------------------
# Mode 3: numeric claims (arithmetic, percentages, applied)
# ---------------------------------------------------------------------------

def _pct(text):
    """Make percent text parseable: "15% of 800" -> ((15/100)*800),
    a bare "15%" -> (15/100); currency words removed."""
    t = str(text or "")
    t = t.replace("₹", " ")
    t = re.sub(r"\bRs\.?\b", " ", t)
    t = re.sub(r"(\d+(?:\.\d+)?)\s*%\s*of\s*(\d+(?:\.\d+)?)",
               r"((\1/100)*\2)", t)
    t = re.sub(r"(\d+(?:\.\d+)?)\s*%", r"(\1/100)", t)
    return t


_UNITS = {"cm", "mm", "km", "m", "kg", "g", "mg", "l", "ml",
          "hr", "hrs", "hour", "hours", "min", "mins", "sec",
          "secs", "rupees", "metre", "metres", "meter", "meters",
          "litre", "litres", "percent", "paise", "years", "days"}


def _seg_value(seg):
    """The numeric value of one '='-segment, or None when the
    segment is a label, prose, or symbolic."""
    s = str(seg or "").strip()
    if not s or not any(ch.isdigit() for ch in s):
        return None
    # Wave 231: a subscript-style LABEL ("a10", "x1", "t2") is
    # a variable name, never a value — the letter-strip
    # candidates below turned "a10" into the bogus value 10
    # and accused a correct AP line ("a10 = 2 + 9 × 3 = 29").
    if re.fullmatch(r"[a-zA-Z]+\d+", s):
        return None
    cands = [s]
    # A trailing UNIT word may be dropped ("120 cm" -> 120) —
    # but only a known unit: trimming any trailing letters
    # turned "2x" into the bogus value 2.
    m = re.match(r"^(.*?)\s*([a-zA-Z]+)$", s)
    if m and m.group(2).lower() in _UNITS and m.group(1).strip():
        cands.append(m.group(1).strip())
    # Wave 231: an area/volume unit carries a superscript
    # ("154 cm²", "64 cm³") — the letter run is the same known
    # unit, so the same drop applies; without it a mensuration
    # working's final line never registered a value at all.
    m = re.match(r"^(.*?)\s*([a-zA-Z]+)[²³]$", s)
    if m and m.group(2).lower() in _UNITS and m.group(1).strip():
        cands.append(m.group(1).strip())
    trimmed2 = re.sub(r"^[a-zA-Z\s]+?(?=[\d(])", "", s).strip()
    if trimmed2 and trimmed2 != s:
        cands.append(trimmed2)
    for cand in cands:
        e = _try_parse(cand)
        if e is not None and e.is_number and not e.free_symbols:
            try:
                v = sp.nsimplify(e, rational=True)
            except Exception:
                v = e
            if isinstance(v, sp.Rational) and v.q > 10 ** 6:
                return float(e)
            return v
    return None


def _num_eq(a, b):
    try:
        if sp.simplify(a - b) == 0:
            return True
    except Exception:
        pass
    try:
        return abs(float(a) - float(b)) <= 1e-6 * max(1.0, abs(float(a)))
    except Exception:
        return False


def _ref_number(answer):
    """The numeric value inside a reference answer ("Rs 680",
    "120", "20%"), or None."""
    t = _pct(answer)
    m = re.search(r"-?\d+(?:\.\d+)?(?:\s*/\s*\d+)?", t)
    if not m:
        return None
    e = _try_parse(m.group(0))
    if e is None or not e.is_number:
        return None
    try:
        return sp.nsimplify(e, rational=True)
    except Exception:
        return e


_SINGLE_VALUE_RE = re.compile(
    r"^\s*(?:[A-Za-z][A-Za-z ]{0,14}?=\s*)?"
    r"(-?\d+(?:\.\d+)?(?:\s*/\s*\d+)?)"
    r"\s*(?:cm²|cm³|m²|m³|mm²|km²|cm|mm|km|m|kg|g|mg|ml|l|"
    r"litres?|square units)?\s*$")


def _single_ref_value(answer):
    """Wave 231: the numeric value of a reference answer that
    is EXACTLY one value — a bare number ("6"), a labelled
    one ("HCF = 6" style prefix) or a unit-carrying one
    ("154 cm²") — else None. This is the strict gate for the
    families Wave 231 widened claims mode to: an answer like
    "HCF = 6, LCM = 36" (two values), "7 is prime" (a verdict)
    or "2^2 × 3^2" (a form) does NOT pass, so those questions
    keep the honest out-of-scope reply instead of a check
    against a wrongly-grabbed first number."""
    m = _SINGLE_VALUE_RE.match(str(answer or ""))
    if not m:
        return None
    e = _try_parse(m.group(1))
    if e is None or not e.is_number:
        return None
    try:
        return sp.nsimplify(e, rational=True)
    except Exception:
        return e


def _check_claims(question, ref, lines, S, ref_val=None):
    if ref_val is None:
        ref_val = _ref_number(ref.get("answer", ""))
    if ref_val is None:
        return _out_of_scope(ref, S)
    checkable = 0
    final_val = None
    final_line = None
    final_raw = None
    for lineno, raw in enumerate(lines, 1):
        line = _clean_line(raw)
        if not line:
            continue
        if "=" in line:
            disp_segs = [s.strip() for s in line.split("=")]
            vals = [_seg_value(_pct(s)) for s in disp_segs]
            if any(v is not None for v in vals):
                checkable += 1
            prev_val = None
            prev_idx = None
            bad = None
            for i, v in enumerate(vals):
                if v is None:
                    continue
                if prev_val is not None and not _num_eq(prev_val, v):
                    bad = (prev_idx, prev_val)
                    break
                prev_val, prev_idx = v, i
            if bad is not None:
                p_idx, p_val = bad
                sugg = f"{disp_segs[p_idx]} = {fmt_num(p_val)}"
                return _mistake(ref, S, lineno, raw, sugg)
            nums = [v for v in vals if v is not None]
            if nums:
                final_val = nums[-1]
                final_line = lineno
                final_raw = raw
            continue
        v = _seg_value(_pct(line))
        if v is not None:
            checkable += 1
            final_val = v
            final_line = lineno
            final_raw = raw
    if checkable == 0:
        return None
    if final_val is None:
        return _incomplete(ref, S, no_final=True)
    if _num_eq(final_val, ref_val):
        return _all_correct(ref, S, False)
    segs = [s.strip() for s in _clean_line(final_raw).split("=")]
    if len(segs) >= 2:
        sugg = " = ".join(segs[:-1] + [fmt_num(ref_val)])
    else:
        sugg = fmt_num(ref_val)
    return _mistake(ref, S, final_line, final_raw, sugg)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

_SIMPLIFY_OPS = {"simplify", "expand", "factor", "factorise",
                 "factorize", "collect"}


# Wave 231 (BUG-006): families whose workings are numeric
# claims through and through — HCF/LCM factorisations,
# mean/median sums, mensuration formula evaluations, AP/GP
# term computations, junior fraction-of — but which v1 left
# out of scope because their result TYPES were not in the
# claims list. They join claims mode ONLY behind
# _single_ref_value: a two-value or verdict answer keeps the
# family out, exactly as before. (Unit conversion stays out
# on purpose: a correct conversion line equates UNEQUAL
# numbers — "2.5 kg = 2500 g" — and claims mode would accuse
# it; trig/geometry-proof/calculus workings likewise stay
# out: their lines are not numeric claims.)
_GATED_CLAIMS_TYPES = {"number_theory", "statistics",
                       "geometry", "sequences", "junior"}


def _scope_of(ref):
    rtype = ref.get("type", "")
    rop = ref.get("op", "")
    # Equation questions wear several op names: the algebra
    # solver's "equation" and applied.py's wrapped-equation
    # ops ("hindi_equation", "hinglish_equation"). Word
    # equations and differential equations stay out of v1.
    if rop == "equation" or (rop.endswith("_equation")
                             and "word" not in rop
                             and "differential" not in rop):
        return "eq"
    if rtype == "algebra" and rop in _SIMPLIFY_OPS:
        return "expr"
    if rtype in ("arithmetic", "applied", "word_problem"):
        return "claims"
    if rtype in _GATED_CLAIMS_TYPES and \
            _single_ref_value(ref.get("answer", "")) is not None:
        return "claims_gated"
    return None


def step_check_result(question, lang=None, flavour_hint=None):
    """The step-check reply for a chat message, or None when
    the message is not a checkable step-check request (the
    caller then runs the completely normal solve flow).

    Wave 129: ``flavour_hint`` lets the two-turn chat flow
    (galti.py) keep the reply in the flavour of the student's
    ORIGINAL intent message — the steps message on its own is
    bare maths and carries no language signal. Default None
    keeps the Wave 85 behaviour byte-for-byte."""
    question = normalize_hinglish_text(question)
    split = _split_message(question)
    if split is None:
        return None
    q_text, lines = split
    ref = solve_question(q_text)
    if solve_failed(q_text, ref) or not str(ref.get("answer", "")).strip():
        return None
    # A letter-soup "solve" (the app's known failure shape on
    # some phrasings) is not a reference solution — never
    # present it as the correct working. Returning None lets
    # the normal fallback layer handle the message instead.
    from fallback import _is_junk
    if _is_junk(q_text, ref):
        return None
    scope = _scope_of(ref)
    # Selected response language wins over the language/script of the
    # submitted steps. This keeps a Marathi/Tamil/Telugu preference stable.
    lang_flavour = {"hi": "dev", "hinglish": "roman"}.get(lang, lang)
    # A two-turn "check my work" flow carries the language style
    # from the student's original intent message. Bare equations in
    # the follow-up contain no language signal, and auto-detection can
    # otherwise mistake them for Hindi; preserve that explicit context.
    flavour = (flavour_hint if flavour_hint in _STR else
               (lang_flavour if lang_flavour in _STR else
                _flavour(question)))
    S = _STR.get(flavour, _STR["en"])
    if scope is None:
        return _out_of_scope(ref, S)
    if scope == "eq":
        return _check_equations(q_text, ref, lines, S)
    if scope == "expr":
        return _check_expressions(q_text, ref, lines, S)
    if scope == "claims_gated":
        return _check_claims(
            q_text, ref, lines, S,
            ref_val=_single_ref_value(ref.get("answer", "")))
    return _check_claims(q_text, ref, lines, S)
