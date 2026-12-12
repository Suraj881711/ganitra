"""Wave 377: x/0 zoo leak (contradictory) + Hindi follow-up
context (product rule, same example, Hindi).

1. "5/0" served "undefined" but "x/0" served SymPy's internal
   "zoo*x" — contradictory answers in one chat. Symbolic
   numerator, simplify dress, zero denominator, larger
   expression and equation shapes must all say undefined /
   no solution, and zoo/nan must never leak.
2. After "Differentiate x^2 sin x", "hindi mai samajhao"
   explained only the last line generically with a 3 x 4
   card, and "isi example ko hindi mai samjhao" / "product
   rule hindi mai samjhao" were not claimed at all. The
   follow-up must explain the product rule on the SAME
   example, in Hindi/Hinglish, with the complete answer.
"""
from doubt import build_doubt_response, parse_followup
from solver.router import solve_question


def _blob(result):
    return " ".join(
        [str(result.get("answer") or ""),
         str(result.get("expression") or ""),
         str(result.get("latex") or "")]
        + [str(s) for s in (result.get("steps") or [])])


def test_symbolic_division_by_zero_is_undefined_not_zoo():
    for q in ("x/0", "simplify x/0", "(x+1)/0", "x^2/0",
              "(sin x)/0", "x/(x-x)", "1/(2-2)",
              "x divided by 0", "x/0 = ?"):
        r = solve_question(q)
        assert "undefined" in r["answer"].lower(), (q, r)
        assert "zoo" not in _blob(r).lower(), (q, r)
        assert "nan" not in _blob(r).lower(), (q, r)


def test_numeric_and_symbolic_zero_division_agree():
    # The contradiction itself: numeric and symbolic dresses
    # of division by zero must give the same verdict.
    for q in ("5/0", "1/0", "0/0", "simplify 1/0"):
        r = solve_question(q)
        assert "undefined" in r["answer"].lower(), (q, r)
        assert "zoo" not in _blob(r).lower(), (q, r)
    r = solve_question("x/0 kitna hota hai")
    assert "undefined hai" in r["answer"], r
    r = solve_question("x ko 0 se divide karo")
    assert "undefined hai" in r["answer"], r
    # Infinity misconception is corrected, not served.
    r = solve_question("x/0 infinity hota hai kya")
    assert "undefined" in r["answer"].lower(), r
    assert "zoo" not in _blob(r).lower(), r


def test_zoo_never_leaks_from_larger_shapes():
    r = solve_question("x/0 + 2")
    assert "undefined" in r["answer"].lower(), r
    assert "zoo" not in _blob(r).lower(), r
    r = solve_question("solve x/0 = 5")
    assert "no solution" in r["answer"].lower(), r
    assert "zoo" not in _blob(r).lower(), r
    r = solve_question("0*x/0")
    assert "undefined" in r["answer"].lower(), r
    assert "nan" not in _blob(r).lower(), r
    # Ordinary solves are untouched by the guard.
    assert solve_question("2x+3=11")["answer"] == "x = 4"
    assert solve_question("x/2")["answer"] == "x/2"


def _product_prev():
    prev = solve_question("Differentiate x^2 sin x")
    assert prev["answer"] == "x^2·cos(x) + 2·x·sin(x)"
    return prev


def test_hindi_followup_product_rule_same_example():
    prev = _product_prev()
    for q in ("hindi mai samajhao",
              "isi example ko hindi mai samjhao",
              "product rule hindi mai samjhao",
              "same example hindi mai samjhao"):
        ref = parse_followup(q)
        assert ref is not None, q
        # Session lang English: the explicit Hindi ask wins.
        built = build_doubt_response(q, ref, prev, lang="en")
        assert built is not None, q
        result, _idx = built
        # Complete final answer, same example, product rule
        # in Hinglish — no generic 3 x 4 card, no quoted
        # English step.
        assert result["answer"] == \
            "x^2·cos(x) + 2·x·sin(x)", q
        joined = " ".join(result["steps"])
        assert "Yahi example" in joined, q
        assert "x^2·sin(x)" in joined, q
        assert "product rule" in joined.lower(), q
        assert "u = x^2" in joined, q
        assert "v = sin(x)" in joined, q
        assert "u' = 2·x" in joined, q
        assert "v' = cos(x)" in joined, q
        assert "3 × 4" not in joined, q
        assert "standard rules" not in joined, q


def test_devanagari_and_english_product_followup():
    prev = _product_prev()
    q = "इसी उदाहरण को हिंदी में समझाओ"
    ref = parse_followup(q)
    assert ref is not None
    result, _idx = build_doubt_response(q, ref, prev,
                                        lang="en")
    joined = " ".join(result["steps"])
    assert "यही उदाहरण" in joined
    assert "x^2·sin(x)" in joined
    assert result["answer"] == "x^2·cos(x) + 2·x·sin(x)"

    q = "explain in english"
    ref = parse_followup(q)
    result, _idx = build_doubt_response(q, ref, prev,
                                        lang="hi")
    joined = " ".join(result["steps"])
    assert "same example" in joined
    assert "product rule" in joined.lower()


def test_fresh_product_ask_not_claimed_on_wrong_context():
    # After a different topic, a product-rule ask is fresh:
    # doubt must decline so the concept layer serves it, and
    # concept-veto shapes are never follow-ups at all.
    prev = solve_question("solve 3x + 5 = 20")
    ref = parse_followup("product rule samjhao")
    assert ref is not None
    assert build_doubt_response(
        "product rule samjhao", ref, prev, lang="hi") is None
    assert parse_followup("product rule kya hota hai") is None
    assert parse_followup("samjhao HCF kya hota hai") is None
    assert parse_followup("hindi mai HCF samjhao") is None
