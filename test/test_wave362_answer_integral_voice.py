"""Wave 362: full-solution Answer box, x e^x integration, voice mic.

1. Answer box: result.latex for an equation is the QUESTION
   equation ("5 x - 3 = 22"), not the answer — answer.html /
   print.html preferred it, so the box showed the equation
   instead of x = 5. Answer text first, latex last resort.
2. Integration: "x e^x ka integration karo" and friends fell
   to the letter-soup fallback and served a Piecewise whose
   second branch reads x^2/2. Every phrasing must give
   (x - 1)e^x + C.
3. Voice: call recogniser was never stopped on the final
   result (mic stayed live through solving/speaking, next
   start died "already running" = dead call), and begin
   showed nothing until the permission promise settled.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANSWER = (ROOT / "templates" / "answer.html").read_text(encoding="utf-8")
PRINT = (ROOT / "templates" / "print.html").read_text(encoding="utf-8")
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")


def test_answer_box_shows_answer_not_question_equation():
    for page in (ANSWER, PRINT):
        box = page[page.index("answer-big") if "answer-big" in page
                   else page.index('class="answer"'):]
        assert box.index("result.answer_tex") < \
            box.index("elif result.latex")
    from solver.router import solve_question
    r = solve_question("Solve 5x - 3 = 22")
    assert r["answer"] == "x = 5"
    assert r["latex"] == "5 x - 3 = 22"  # question, not answer


def test_x_ex_integration_every_phrasing():
    from solver.router import solve_question
    for q in ("Integrate x e^x", "x e^x ka integration karo",
              "x e^x integrate karo", "x e^x integration",
              "samakalan x e^x", "x*e^x ka integration",
              "∫ x·e^x dx", "integrate x.e^x", "∫xe^xdx",
              "Integrate x e^x dx step by step",
              "x e^x ka integral"):
        r = solve_question(q)
        assert r["answer"] == "(x - 1)·e^x + C", (q, r["answer"])
        assert "x^2/2" not in r["answer"]
    r = solve_question("Definite integral x e^x 0 to 1")
    assert r["answer"] == "1"


def test_integration_howto_not_letter_soup():
    from solver.router import solve_question
    r = solve_question("integration kaise karte hain")
    assert "Piecewise" not in (r.get("answer") or "")
    assert "x^2/2" not in (r.get("answer") or "")


def test_voice_mic_stops_and_call_not_dead():
    # Final result stops the mic before solving/speaking.
    final = INDEX[INDEX.index("if (finalText) {"):]
    assert final.index("stopCallRecognition()") < \
        final.index('voiceCallSetPhase("waiting")')
    # abort() releases the device; one recogniser at a time.
    assert "callRecog.abort()" in INDEX
    assert "recog.abort()" in INDEX
    start = INDEX[INDEX.index("function startCallRecognition"):]
    assert start.index("stopCallRecognition();") < \
        start.index("new SR()")
    # Orphan recogniser cannot reopen the call.
    assert "if (callRecog !== mine) return;" in INDEX
    # Start failure is not swallowed silently.
    assert "callStartFails" in INDEX
    # Call bar shows immediately (waiting), permission after.
    begin = INDEX[INDEX.index("function beginVoiceCall()"):]
    assert begin.index('voiceCallSetPhase("waiting")') < \
        begin.index("getUserMedia")
    # End stops both recognisers.
    assert "stopCallRecognition();\n          stopRecognition();" \
        in INDEX
