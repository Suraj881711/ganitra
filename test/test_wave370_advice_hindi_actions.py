"""Wave 370: Teacher Advice galat (unitary on linear equation),
Hindi follow-up adhoora Answer, answer actions composer peeche."""
from pathlib import Path

from doubt import build_doubt_response, parse_followup
from human_brain import parse_human_followup
from i18n import advice_for
from solver.router import solve_question

ROOT = Path(__file__).resolve().parent.parent
PREV = {"type": "algebra", "op": "equation", "answer": "x = 5",
        "steps": ["Subtract 5 from both sides: 3·x = 15",
                  "Divide both sides by 3: x = 5",
                  "Solution: x = 5"]}


def test_linear_equation_advice_not_unitary():
    r = solve_question(
        "Solve step by step: 5x - 3 = 22, find x and check "
        "the answer")
    assert r["answer"] == "x = 5"
    adv = advice_for(r, "en")
    assert "unit" not in adv.lower()
    assert "balanc" in adv.lower()


def test_speed_advice_is_speed_not_unitary():
    r = solve_question(
        "A train travels 180 km in 3 hours. Find its speed "
        "step by step.")
    adv = advice_for(r, "en")
    assert "Speed = distance" in adv
    assert "one unit" not in adv.lower()


def test_hindi_followup_claimed_and_answer_complete():
    for q in ("hindi mai samajhao", "hindi me samjhao",
              "explain in english", "samajhao"):
        ref = parse_followup(q)
        assert ref is not None, q
        result, _idx = build_doubt_response(q, ref, PREV,
                                            lang="hi")
        # Adhoora beech-wala step Answer nahi banna chahiye.
        assert result["answer"] == "x = 5", q
    # Step 1 poochne par bhi Answer pura final hi rahega.
    ref = parse_followup("step 1 hindi mai samajhao")
    result, idx = build_doubt_response(
        "step 1 hindi mai samajhao", ref, PREV, lang="hi")
    assert idx == 0
    assert result["answer"] == "x = 5"
    assert "3·x = 15" in " ".join(result["steps"])


def test_human_followup_language_switch():
    assert parse_human_followup("hindi mai samajhao") == "explain"
    assert parse_human_followup("samajhao") == "explain"
    # Fresh question kabhi claim nahi hoga.
    assert parse_human_followup(
        "hindi mai HCF samajhao") is None


def test_answer_actions_clear_of_composer():
    html = (ROOT / "templates" / "index.html").read_text(
        encoding="utf-8")
    assert "scroll-padding-bottom:36px" in html
    assert "body.chat-page.chat-active .chat-log" \
           "{padding-bottom:36px!important}" in html
