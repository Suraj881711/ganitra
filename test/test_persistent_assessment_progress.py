"""Persistent assessment history and account isolation."""
import accounts


def _signup(client, name):
    username = name.lower().replace(" ", ".")
    response = client.post("/signup", data={
        "name": name, "username": username,
        "email": f"{username}@example.test",
        "class": "10", "board": "CBSE",
        "password": "persist-test-123",
        "confirm": "persist-test-123",
    })
    assert response.status_code == 302
    with client.session_transaction() as session:
        return session["user_id"]


def test_test_reports_persist_and_are_scoped_to_the_owner(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()
    first = _signup(client, "Assessment First")
    second = _signup(client, "Assessment Second")
    report_id = accounts.save_test_report(first, {
        "score": 8, "total": 10, "remark_key": "parent_remark_good",
        "lost_topics": ["algebra"], "chapter": "Class 10 algebra",
        "celebrate": True,
    })
    assert report_id
    accounts.save_test_report(second, {
        "score": 1, "total": 10, "remark_key": "parent_remark_retry",
        "lost_topics": ["geometry"], "chapter": "Geometry",
        "celebrate": False,
    })
    rows = accounts.list_test_reports(first)
    assert len(rows) == 1
    assert rows[0]["score"] == 8
    assert rows[0]["lost_topics"] == ["algebra"]
    assert rows[0]["celebrate"] is True
    assert accounts.count_test_stars(first) == 1
    assert accounts.list_test_reports(second)[0]["score"] == 1
    assert accounts.count_test_stars(second) == 0


def test_chapter_test_score_survives_session_report_loss(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mpl"))
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()
    user_id = _signup(client, "Assessment Relogin")
    start = client.post("/test/start", json={
        "class_num": 10, "topic": "algebra",
    })
    assert start.status_code == 200
    payload = start.get_json()
    answers = [""] * len(payload["questions"])
    submitted = client.post("/test/submit", json={
        "test_id": payload["test_id"],
        "answers": answers,
        "time_taken": 30,
    })
    assert submitted.status_code == 200
    result = submitted.get_json()
    assert result["ok"] is True
    assert result["score"] == 0
    assert accounts.list_test_reports(user_id)[0]["score"] == 0

    # Simulate session expiry/cookie loss: the database is authoritative.
    with client.session_transaction() as session:
        session.pop("last_test_report", None)
        session.pop("test_star_count", None)
    page = client.get("/progress")
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    assert f"0 / {result['total']}" in html
    assert "Recent test attempts" in html


def test_assessment_history_limit_and_order(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "reports.db"))
    user_id, _ = accounts.create_user(
        "history.user", "10", "CBSE", 10, "persist-test-123",
        "", "", "", email="history@example.test")
    for score in range(3):
        accounts.save_test_report(user_id, {
            "score": score, "total": 10,
            "remark_key": "parent_remark_retry",
            "lost_topics": [], "celebrate": False,
        })
    rows = accounts.list_test_reports(user_id, limit=2)
    assert [r["score"] for r in rows] == [2, 1]
