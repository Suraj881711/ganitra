"""HTTP regression: strict quadratic chat answers without importing router."""

import json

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



def test_streaming_chat_route_answers_quadratic_before_ai_import(monkeypatch):
    import builtins
    import json

    monkeypatch.setenv("GANITRA_AI_STREAM", "1")

    def forbidden(*args, **kwargs):
        raise AssertionError("strict quadratic reached the solver/provider path")

    monkeypatch.setattr(api, "solve_question", forbidden)
    monkeypatch.setattr(api, "with_fallback", forbidden)
    original_import = builtins.__import__

    def guarded_import(name, *args, **kwargs):
        if name == "ai_stream":
            raise AssertionError("strict quadratic imported the AI stream")
        return original_import(name, *args, **kwargs)

    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()
    monkeypatch.setattr(builtins, "__import__", guarded_import)

    for question in ("Solve x^2 - 5x + 6 = 0", "x^2-5x+6=0"):
        response = client.post(
            "/api/solve/stream", json={"question": question})
        assert response.status_code == 200
        assert response.mimetype == "text/event-stream"
        frame = response.get_data(as_text=True).strip()
        assert frame.startswith("data: ")
        event = json.loads(frame[len("data: "):])
        assert event["type"] == "final"
        result = event["payload"]["result"]
        assert result["answer"] == "x = 2, x = 3"
        assert result["verified"] is True
        assert len(result["steps"]) >= 7



def test_main_streaming_quadratic_guards_heavy_solver_and_provider(monkeypatch):
    import ai_stream

    monkeypatch.setenv("GANITRA_AI_STREAM", "1")

    def forbidden(*args, **kwargs):
        raise AssertionError("strict quadratic entered the heavy solver/provider path")

    monkeypatch.setattr(api, "solve_question", forbidden)
    monkeypatch.setattr(api, "_solve_friendly", forbidden)
    monkeypatch.setattr(ai_stream, "stream_ai_events", forbidden)
    app = create_app()
    app.config.update(TESTING=True)
    response = app.test_client().post(
        "/api/solve/stream",
        json={"question": "x^2-5x+6=0", "chat_id": "quadratic-stream-main"})
    assert response.status_code == 200
    assert response.mimetype == "text/event-stream"
    frame = response.get_data(as_text=True).strip()
    event = json.loads(frame.removeprefix("data: ").strip())
    assert event["type"] == "final"
    result = event["payload"]["result"]
    assert result["answer"] == "x = 2, x = 3"
    assert result["verified"] is True
    assert len(result["steps"]) >= 7



def test_api_free_stream_uses_classic_local_solve_without_ai_stream_import(
        monkeypatch):
    import builtins

    from flask import jsonify

    monkeypatch.setenv("GANITRA_AI_STREAM", "1")
    monkeypatch.setattr(api, "_external_ai_runtime_enabled", lambda: False)
    monkeypatch.setattr(
        api, "api_solve",
        lambda: jsonify({"ok": True, "result": {"answer": "local-only"}}))
    original_import = builtins.__import__

    def guarded_import(name, *args, **kwargs):
        if name == "ai_stream":
            raise AssertionError("API-free streaming imported ai_stream")
        return original_import(name, *args, **kwargs)

    app = create_app()
    app.config.update(TESTING=True)
    monkeypatch.setattr(builtins, "__import__", guarded_import)
    response = app.test_client().post(
        "/api/solve/stream", json={"question": "What is photosynthesis?"})

    assert response.status_code == 200
    assert response.mimetype == "text/event-stream"
    frame = response.get_data(as_text=True).strip()
    assert frame.startswith("data: ")
    event = __import__("json").loads(frame[len("data: "):])
    assert event["type"] == "final"
    assert event["payload"]["result"]["answer"] == "local-only"
