"""HTTP regression: strict quadratic chat answers without importing router."""

import api
from app import create_app


def test_strict_quadratic_chat_route_bypasses_solver(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("quadratic request entered heavyweight solver")

    monkeypatch.setattr(api, "solve_question", forbidden)
    monkeypatch.setattr(api, "with_fallback", forbidden)
    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()

    for question in ("Solve x^2 - 5x + 6 = 0", "x^2-5x+6=0"):
        response = client.post("/api/solve", json={"question": question})
        assert response.status_code == 200
        payload = response.get_json()
        assert payload["ok"] is True
        result = payload["result"]
        assert result["answer"] == "x = 2, x = 3"
        assert result["verified"] is True
        assert len(result["steps"]) >= 7
