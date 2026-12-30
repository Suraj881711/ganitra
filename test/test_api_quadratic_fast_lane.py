"""Endpoint regressions for the strict, no-solver quadratic chat fast lane."""

import json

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
        assert payload["result"]["answer"] == "x = 2, x = 3"
        assert payload["result"]["verified"] is True
        assert payload["result"]["steps"]



def test_application_startup_does_not_import_sympy_or_router(tmp_path):
    import os
    import subprocess
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    code = (
        "import sys; from app import create_app; "
        "app = create_app(); "
        "assert 'solver.router' not in sys.modules; "
        "assert 'sympy' not in sys.modules"
    )
    env = os.environ.copy()
    env["GANITRA_DB_PATH"] = str(tmp_path / "startup.db")
    env["MPLCONFIGDIR"] = str(tmp_path / "mpl")
    completed = subprocess.run(
        [sys.executable, "-c", code], cwd=str(root), env=env,
        capture_output=True, text=True, timeout=20)
    assert completed.returncode == 0, completed.stdout + completed.stderr



def test_streaming_chat_endpoint_answers_quadratic_before_solver(
        monkeypatch):
    monkeypatch.setenv("GANITRA_AI_STREAM", "1")
    def forbidden(*args, **kwargs):
        raise AssertionError("streaming quadratic entered the heavy pipeline")

    import builtins

    monkeypatch.setattr(api, "solve_question", forbidden)
    monkeypatch.setattr(api, "_solve_friendly", forbidden)
    app = create_app()
    app.config.update(TESTING=True)
    original_import = builtins.__import__

    def guarded_import(name, *args, **kwargs):
        if name == "ai_stream":
            raise AssertionError("quadratic fast lane imported AI streaming")
        return original_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", guarded_import)
    for question in ("Solve x^2 - 5x + 6 = 0", "x^2-5x+6=0"):
        response = app.test_client().post(
            "/api/solve/stream",
            json={"question": question, "chat_id": "quadratic-stream"})
        assert response.status_code == 200
        assert response.mimetype == "text/event-stream"
        frame = response.get_data(as_text=True).strip()
        event = json.loads(frame.removeprefix("data: ").strip())
        assert event["type"] == "final"
        payload = event["payload"]
        assert payload["ok"] is True
        assert payload["result"]["answer"] == "x = 2, x = 3"
        assert payload["result"]["verified"] is True
