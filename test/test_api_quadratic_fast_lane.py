"""Endpoint regressions for the strict, no-solver quadratic chat fast lane."""

import api
from app import create_app


def test_chat_endpoint_answers_strict_quadratic_before_solver(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("strict quadratic reached the heavy solve pipeline")

    monkeypatch.setattr(api, "solve_question", forbidden)
    monkeypatch.setattr(api, "with_fallback", forbidden)
    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()

    for question in (
        "Solve x^2 - 5x + 6 = 0",
        "x^2-5x+6=0",
    ):
        response = client.post("/api/solve", json={"question": question})
        assert response.status_code == 200
        payload = response.get_json()
        assert payload["ok"] is True
        assert payload["result"]["answer"] == "x = 2 or x = 3"
        assert payload["result"]["verified"] is True
        assert payload["result"]["steps"]
