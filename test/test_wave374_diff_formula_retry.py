"""Wave 374: differentiation formula list is local/instant
(Hinglish/English/Hindi), never AI-dependent; a server-slow
failure auto-retries once in the browser."""

import os
import time

import formula_req

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _steps(payload):
    return "\n".join(payload["result"]["steps"])


def test_hinglish_diff_formula_list_local():
    t0 = time.monotonic()
    pay = formula_req.handle_message(
        {}, None, None, "diff ke formula list chahiye")
    assert time.monotonic() - t0 < 1.0
    assert pay["ok"] is True
    body = _steps(pay)
    assert "d/dx (xⁿ) = n·xⁿ⁻¹" in body
    assert "d/dx (sin x) = cos x" in body
    assert "d/dx (eˣ) = eˣ" in body
    assert "Chain" in body
    assert "sawal bhejo" in body  # Hinglish tail


def test_english_and_hindi_flavours():
    en = formula_req.handle_message(
        {}, None, None,
        "Give me the list of differentiation formulas")
    assert "Formula List" in en["result"]["answer"]
    assert "Basic formulas" in _steps(en)
    dev = formula_req.handle_message(
        {}, None, None, "अवकलन के सूत्रों की सूची चाहिए")
    assert "सूत्र सूची" in dev["result"]["answer"]
    assert "मूल सूत्र" in _steps(dev)
    assert "d/dx (log x) = 1/x" in _steps(dev)


def test_variants_claimed():
    for q in ("differentiation ke sare formula batao",
              "derivative formulas list",
              "diff formula chahiye",
              "avkalan ke sutra list do"):
        assert formula_req.parse_formula_request(q), q


def test_concrete_problems_never_captured():
    for q in ("differentiate x^2 + 3x",
              "sin x ka derivative batao",
              "d/dx (x^3) = ?",
              "2x + 3 = 7 solve karo",
              "integration ke formula list chahiye",
              "trigonometry ke formula list chahiye"):
        assert formula_req.handle_message(
            {}, None, None, q) is None, q


def test_wired_before_solver_and_ai():
    api = open(os.path.join(ROOT, "api.py"),
               encoding="utf-8").read()
    assert api.count("formula_req.handle_message") >= 1
    assert "import formula_req" in api
    # session-less hook sits before the negative cache /
    # solver call, so no AI leg can be reached first.
    assert api.index("_formula374") < api.index(
        "cached = get_negative")


def test_server_slow_auto_retry_once():
    html = open(os.path.join(ROOT, "templates", "index.html"),
                encoding="utf-8").read()
    assert "function solveClassic(retried)" in html
    assert "solveClassic(true)" in html
    assert "!retried && !browserOff374 && !aborted374" in html
