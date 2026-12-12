"""Wave 369: x^2 must never render x··2, and a factorable
quadratic must carry its factor step.

Root of x··2: SymPy str() spells a power "x**2"; several
display helpers folded "*" -> "·" without folding "**" -> "^"
first, so the power became a doubled middle dot.  Fixed at
every such helper, plus a display guard in notation for old
saved/AI lines that already carry "··".

Root of the missing factor step: algebra._quadratic_steps
jumped from standard form straight to discriminant/formula.
It now inserts "Factorise the left side: (x - 3)·(x - 2) = 0"
+ one "<factor> = 0 gives x = <root>" line per distinct
factor when the quadratic splits over the rationals.
"""
import sympy as sp

from notation import pretty_notation, texify_line
from solver.router import solve_question
from solver.wave206 import _root_str
from solver.wave212 import _pretty

x = sp.symbols("x")


def test_sympy_power_never_double_dot():
    assert _root_str(x**2 - 5 * x + 6) == "x^2 - 5·x + 6"
    assert _pretty("x**2 - 5*x") == "x^2 - 5·x"
    assert "··" not in _root_str(sp.expand((x - 2) * (x - 3)))


def test_notation_guard_restores_power():
    assert texify_line("Solve x··2 - 5·x + 6 = 0") == \
        r"Solve \(x^2 - 5 \cdot x + 6 = 0\)"
    assert pretty_notation("x··2 - 5x + 6") == "x² - 5x + 6"


def test_quadratic_factor_step_present():
    r = solve_question("Solve x^2 - 5x + 6 = 0")
    assert r["answer"] == "x = 2, x = 3"
    assert "Factorise the left side: (x - 3)·(x - 2) = 0" \
        in r["steps"]
    assert "x - 3 = 0 gives x = 3" in r["steps"]
    assert "x - 2 = 0 gives x = 2" in r["steps"]
    # Factor step sits before the discriminant/formula steps.
    joined = " | ".join(r["steps"])
    assert joined.index("Factorise") < joined.index("Discriminant")


def test_quadratic_factor_step_general_and_repeated():
    r = solve_question("Solve 2x^2 - 7x + 3 = 0")
    assert any(s.startswith("Factorise the left side:")
               for s in r["steps"])
    assert "2·x - 1 = 0 gives x = 1/2" in r["steps"]
    r = solve_question("Solve x^2 - 2x + 1 = 0")
    assert "Factorise the left side: (x - 1)^2 = 0" in r["steps"]
    assert "x - 1 = 0 gives x = 1" in r["steps"]


def test_irrational_quadratic_no_fake_factor_step():
    r = solve_question("Solve x^2 - 2x - 1 = 0")
    assert not any(s.startswith("Factorise") for s in r["steps"])
    assert any("Quadratic formula" in s for s in r["steps"])
