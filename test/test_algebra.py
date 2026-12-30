from solver.router import solve_question

def test_linear_equation():
    r = solve_question("2*x + 3 = 7")
    assert r["type"] == "algebra"
    sols = r.get("solutions")
    assert isinstance(sols, list) and len(sols) >= 1



def test_quadratic_equation_uses_fast_builtin_solver():
    r = solve_question("Solve x^2 - 5x + 6 = 0")
    assert r["type"] == "algebra"
    assert r["op"] == "equation"
    assert set(r["solutions"]) == {"2", "3"}
    assert "x = 2" in r["answer"]
    assert "x = 3" in r["answer"]
    assert any("Factorise" in step for step in r["steps"])
