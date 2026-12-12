"""Wave 383: formula lists for ALL topics + single
named formulas, local/instant, Hinglish/Hindi/English
(Suraj: "all topics ke formula hone chahiye", "jo bhi
formula mange wo milna chahiye — ek formula bhi, naam
se mange toh wahi formula turant sahi mile")."""

import time

import formula_req


def _pay(q):
    return formula_req.handle_message({}, None, None, q)


def _body(q):
    pay = _pay(q)
    assert pay and pay["ok"] is True, q
    return pay["result"]["answer"] + "\n" + "\n".join(
        pay["result"]["steps"])


TOPIC_ASKS = [
    ("integration ke formula list chahiye",
     "∫sin x dx = −cos x + C"),
    ("trigonometry ke formula list chahiye",
     "sin²θ + cos²θ = 1"),
    ("algebra ke sare formula batao",
     "(a+b)² = a² + 2ab + b²"),
    ("mensuration formula list", "Area = πr²"),
    ("geometry ke formula do", "Pythagoras"),
    ("matrix ke formula list chahiye", "A⁻¹ = adj(A)/|A|"),
    ("vectors ke formula batao", "a⃗·b⃗"),
    ("probability ke formula chahiye", "P(E)"),
    ("statistics formula list", "Mean x̄ = Σxᵢ/n"),
    ("AP GP ke formula list", "aₙ = a + (n−1)d"),
    ("coordinate geometry ke formula", "Distance = √"),
    ("sets ke formula list", "n(A ∪ B)"),
    ("complex number ke formula", "|z| = √(x²+y²)"),
    ("limits ke formula batao", "lim(x→0) sin x/x = 1"),
    ("differential equation ke formula list",
     "Integrating Factor"),
    ("percent ke formula batao", "Percent ="),
    ("profit and loss formula list", "Labh = SP − CP"),
    ("binomial theorem ke formula", "Tᵣ₊₁ = ⁿCᵣ"),
    ("permutation combination ke formula", "ⁿPᵣ"),
    ("3d geometry ke formula", "Plane: ax+by+cz+d = 0"),
    ("diff ke formula list chahiye",
     "d/dx (sin x) = cos x"),
]


def test_all_topics_formula_lists_local():
    for q, needle in TOPIC_ASKS:
        t0 = time.monotonic()
        body = _body(q)
        assert time.monotonic() - t0 < 1.0, q
        assert needle in body, (q, needle)


def test_hindi_and_english_topic_lists():
    dev = _body("समाकलन के सूत्रों की सूची चाहिए")
    assert "सूत्र सूची" in dev and "मूल सूत्र" in dev
    assert "∫xⁿ dx" in dev
    en = _body("list of trigonometry formulas")
    assert "Formula List" in en
    assert "sin(A+B) = sin A cos B + cos A sin B" in en
    roman = _body("integration ke formula list chahiye")
    assert "sawal bhejo" in roman  # Hinglish tail


NAMED_ASKS = [
    ("area of circle ka formula", "πr²"),
    ("quadratic formula batao", "√(b²−4ac)"),
    ("heron formula", "√[s(s−a)(s−b)(s−c)]"),
    ("distance formula kya hai", "√[(x₂−x₁)²"),
    ("sin2A ka formula", "2 sin A cos A"),
    ("cos(A+B) formula", "cos A cos B − sin A sin B"),
    ("product rule batao", "u·(dv/dx)"),
    ("chain rule ka formula", "f′(g(x))"),
    ("sin x ke derivative ka formula",
     "d/dx (sin x) = cos x"),
    ("integration by parts formula", "∫u·v dx"),
    ("bayes theorem formula", "P(Eᵢ|A)"),
    ("compound interest ka formula", "P(1 + R/100)^T"),
    ("volume of cone formula", "(1/3)πr²h"),
    ("AP ka nth term formula", "a + (n−1)d"),
    ("variance ka formula", "Σ(xᵢ − x̄)²/n"),
    ("determinant ka formula", "ad − bc"),
    ("pythagoras theorem batao", "Karn²"),
]


def test_single_named_formula_by_name():
    for q, needle in NAMED_ASKS:
        body = _body(q)
        assert needle in body, (q, needle)
        # A single ask gets the single formula, not a
        # whole topic list.
        assert len(_pay(q)["result"]["steps"]) <= 5, q


def test_all_topics_index():
    body = _body("sab topics ke formula list do")
    for name in ("Integration", "Trigonometry",
                 "Matrices and Determinants", "Vectors",
                 "Probability"):
        assert name in body
    assert _pay("formula list chahiye") is not None


def test_concrete_problems_never_captured():
    for q in ("differentiate x^2 + 3x",
              "sin x ka derivative batao",
              "2x + 3 = 7 solve karo",
              "d/dx (x^3) = ?",
              "integrate x^2 dx",
              "physics ke formula list chahiye",
              "circle ka area 154 hai radius nikalo",
              "Find the area of a triangle with sides 5 cm, 12 cm and 13 cm using Heron's formula",
              "what is 15 percent of 200"):
        assert _pay(q) is None, q
