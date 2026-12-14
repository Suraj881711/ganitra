"""Regression coverage for persistent student memory and adaptive practice."""
import accounts
import student_intelligence as si


import pytest


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "student-api.sqlite3"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    application = create_app()
    application.config["TESTING"] = True

    # Route tests use synthetic user keys in the student-learning DB. Return
    # a row-shaped account for those IDs instead of weakening production
    # session validation or skipping it under TESTING.
    def synthetic_account(user_id):
        if not user_id:
            return None
        from flask import session
        class_num = session.get("saathi_class", 8)
        board = session.get("board", "CBSE")
        return {
            "id": user_id, "name": str(user_id),
            "display_name": str(user_id), "class_num": class_num,
            "board": board, "board_text": board,
            "class_text": str(class_num), "medium": "English",
            "created_at": 0,
        }
    monkeypatch.setattr(accounts, "get_user_by_id", synthetic_account)
    return application.test_client()


def _db(tmp_path, monkeypatch):
    path = tmp_path / "student-memory.sqlite3"
    monkeypatch.setattr(accounts, "db_path", lambda: str(path))
    return path


def test_memory_persists_across_calls_and_is_account_scoped(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    assert si.record_turn(
        "student-a", "Solve 2x + 3 = 9",
        {"answer": "x = 3", "steps": ["verified"]},
        chat_id="chat-1", student_class=8, now=10)
    memory = si.get_context("student-a", chat_id="chat-1")
    assert memory[-1]["topic"] == "algebra"
    assert memory[-1]["answer"] == "x = 3"
    assert memory[-1]["student_class"] == 8
    assert si.get_context("student-b") == []


def test_context_memory_is_bounded_and_prefers_current_chat(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    for i in range(3):
        si.record_turn("s1", f"What is triangle area {i}?", {"answer": str(i)},
                       chat_id="old", now=i + 1)
    si.record_turn("s1", "What is circle area?", {"answer": "154"},
                   chat_id="current", now=9)
    memory = si.get_context("s1", chat_id="current", limit=2)
    assert len(memory) == 1
    assert memory[-1]["question"] == "What is circle area?"


def test_weak_area_uses_only_explicit_assessment_outcomes(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    # Ordinary bot answers must not be misrepresented as student scores.
    si.record_turn("s1", "Triangle area", {"answer": "154"})
    si.record_assessment("s1", "Triangle area of circle", is_correct=False)
    si.record_assessment("s1", "Find area of triangle", is_correct=False)
    si.record_assessment("s1", "Find area of triangle", is_correct=True)
    profile = si.learning_profile("s1")
    geometry = next(row for row in profile["topics"]
                    if row["topic"] == "geometry")
    assert geometry["attempts"] == 3
    assert geometry["accuracy"] == 1 / 3
    assert geometry in profile["weak_topics"]


def test_learning_profile_honours_recent_attempt_limit(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    si.record_assessment("s1", "Solve linear equation", is_correct=True, now=1)
    si.record_assessment("s1", "Solve polynomial equation", is_correct=False, now=2)
    si.record_assessment("s1", "Solve linear equation", is_correct=False, now=3)
    profile = si.learning_profile("s1", limit=2)
    algebra = next(row for row in profile["topics"]
                   if row["topic"] == "algebra")
    assert algebra["attempts"] == 2
    assert algebra["correct"] == 0
    assert algebra["incorrect"] == 2


def test_hindi_calculus_topic_is_classified():
    assert si.infer_topic("अवकलन x^2 का कीजिए") == "calculus"


def test_recommendations_are_class_aware_and_explain_why(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    si.record_assessment("s1", "Solve linear equation", is_correct=False)
    si.record_assessment("s1", "Solve polynomial equation", is_correct=False)
    recs = si.recommend_practice("s1", student_class=9, count=3)
    assert recs[0]["topic"] == "algebra"
    assert recs[0]["student_class"] == 9
    assert "accuracy" in recs[0]["reason"]


def test_no_assessment_returns_diagnostic_not_fake_weakness(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    recs = si.recommend_practice("new-student", student_class=6)
    assert recs[0]["topic"] == "general_maths"
    assert "diagnostic" in recs[0]["reason"]



def test_recommendations_api_requires_account_and_returns_profile(client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    response = client.get("/api/learning/recommendations")
    assert response.status_code == 401
    with client.session_transaction() as sess:
        sess["user_id"] = "student-api"
        sess["saathi_class"] = 10
    si.record_assessment("student-api", "Solve linear equation", is_correct=False)
    si.record_assessment("student-api", "Solve polynomial equation", is_correct=False)
    response = client.get("/api/learning/recommendations")
    payload = response.get_json()
    assert response.status_code == 200
    assert payload["ok"] is True
    assert payload["recommendations"][0]["topic"] == "algebra"
    assert payload["recommendations"][0]["student_class"] == 10


def test_verified_ai_turn_is_persisted_but_unverified_provider_output_is_not(
        tmp_path, monkeypatch):
    from flask import Flask, session
    from api import _ctx_record

    _db(tmp_path, monkeypatch)
    app = Flask("ganitra-memory-test")
    app.secret_key = "test-only"
    with app.test_request_context("/api/solve"):
        session["user_id"] = "ai-student"
        session["saathi_class"] = 10
        _ctx_record("c7", "Solve 2x + 3 = 9", {
            "answer": "x = 3", "steps": ["2x = 6", "x = 3"],
            "fallback_kind": "gemini",
            "ai_verification": "deterministic",
        })
        _ctx_record("c7", "Find HCF of 12 and 18", {
            "answer": "999", "fallback_kind": "groq",
        })

    memory = si.get_context("ai-student", chat_id="c7")
    assert len(memory) == 1
    assert memory[0]["question"] == "Solve 2x + 3 = 9"
    assert memory[0]["answer"] == "x = 3"


def test_context_never_crosses_chat_boundary(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    si.record_turn("same-student", "Solve 2x+3=9", {"answer": "x=3"},
                   chat_id="chat-A", now=1)
    si.record_turn("same-student", "Find triangle area", {"answer": "24"},
                   chat_id="chat-B", now=2)
    assert [x["question"] for x in si.get_context(
        "same-student", chat_id="chat-A")] == ["Solve 2x+3=9"]
    assert [x["question"] for x in si.get_context(
        "same-student", chat_id="chat-B")] == ["Find triangle area"]


def test_notes_api_is_private_and_owner_scoped(client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    assert client.get("/api/learning/notes").status_code == 401
    with client.session_transaction() as sess:
        sess["user_id"] = "owner"
    created = client.post("/api/learning/notes",
                          json={"title": "Formulae", "body": "Area = pi r squared"})
    assert created.status_code == 201
    note_id = created.get_json()["note_id"]
    updated = client.put("/api/learning/notes",
                         json={"note_id": note_id, "title": "Updated",
                               "body": "Updated formula"})
    assert updated.status_code == 200
    assert client.get("/api/learning/notes").get_json()["notes"][0]["title"] == "Updated"
    with client.session_transaction() as sess:
        sess["user_id"] = "other"
    assert client.get("/api/learning/notes").get_json()["notes"] == []
    assert client.delete(f"/api/learning/notes/{note_id}").status_code == 404
    with client.session_transaction() as sess:
        sess["user_id"] = "owner"
    assert client.delete(f"/api/learning/notes/{note_id}").status_code == 200


def test_authenticated_practice_check_records_trusted_grade(client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    with client.session_transaction() as sess:
        sess["user_id"] = "practice-student"
        sess["pm_item"] = {
            "question": "Solve 2x + 3 = 9",
            "answer": "x = 3",
            "answer_value": None,
            "kind": "linear_equation",
            "params": {"a": 2, "b": 3, "c": 9},
        }
    response = client.post("/practice-mode/check", json={"answer": "x = 3"})
    assert response.status_code == 200
    profile = si.learning_profile("practice-student")
    assert profile["assessed"] == 1
    assert profile["topics"][0]["topic"] == "algebra"


def test_admin_analytics_requires_explicit_allowlist(client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    with client.session_transaction() as sess:
        sess["user_id"] = "ordinary-student"
    monkeypatch.setenv("GANITRA_ADMIN_USER_IDS", "trusted-admin")
    assert client.get("/api/admin/analytics").status_code == 403
    with client.session_transaction() as sess:
        sess["user_id"] = "trusted-admin"
    response = client.get("/api/admin/analytics")
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["ok"] is True
    assert "students_with_learning_events" in payload["analytics"]
    assert "user_id" not in str(payload["analytics"])


def test_assessment_run_history_is_persistent_idempotent_and_private(
        tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    assert si.record_assessment_run(
        "student-a", "attempt-1", "Chapter Test", 8, 10,
        student_class=9, now=10)
    assert not si.record_assessment_run(
        "student-a", "attempt-1", "Chapter Test", 9, 10,
        student_class=9, now=11)
    rows = si.list_assessment_runs("student-a")
    assert len(rows) == 1
    assert rows[0]["score"] == 8
    assert rows[0]["total"] == 10
    assert rows[0]["student_class"] == 9
    assert si.list_assessment_runs("student-b") == []
    assert not si.record_assessment_run(
        "student-a", "bad", "Invalid", 11, 10)


def test_saved_questions_api_crud_and_account_isolation(client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    assert client.get("/api/learning/saved-questions").status_code == 401
    with client.session_transaction() as sess:
        sess["user_id"] = "saved-owner"
    created = client.post("/api/learning/saved-questions", json={
        "question": "Solve 2x + 3 = 9", "answer": "x = 3"})
    assert created.status_code == 201
    question_id = created.get_json()["question_id"]
    assert client.get("/api/learning/saved-questions").get_json()["questions"][0]["question"] == "Solve 2x + 3 = 9"
    with client.session_transaction() as sess:
        sess["user_id"] = "saved-other"
    assert client.get("/api/learning/saved-questions").get_json()["questions"] == []
    assert client.delete(
        f"/api/learning/saved-questions/{question_id}").status_code == 404
    with client.session_transaction() as sess:
        sess["user_id"] = "saved-owner"
    assert client.delete(
        f"/api/learning/saved-questions/{question_id}").status_code == 200
    assert client.get("/api/learning/saved-questions").get_json()["questions"] == []


def test_notes_and_saved_questions_frontend_routes_are_account_gated(client):
    assert client.get("/notes").status_code == 302
    assert client.get("/saved").status_code == 302
    with client.session_transaction() as sess:
        sess["user_id"] = "workspace-student"
    assert client.get("/notes").status_code == 200
    assert client.get("/saved").status_code == 200


def test_progress_page_includes_persistent_assessment_accuracy(
        client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    with client.session_transaction() as sess:
        sess["user_id"] = "progress-student"
    si.record_assessment("progress-student", "Solve linear equation",
                         is_correct=True)
    si.record_assessment("progress-student", "Solve polynomial equation",
                         is_correct=False)
    response = client.get("/progress")
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    assert "Assessed attempts" in page
    assert "2" in page
    assert "Assessment accuracy" in page
    assert "50%" in page


def test_main_practice_quiz_records_each_authenticated_grade(
        client, tmp_path, monkeypatch):
    import app as app_module
    _db(tmp_path, monkeypatch)
    monkeypatch.setattr(app_module, "generate_quiz", lambda topic, difficulty: [
        {"question": "Solve 2x + 3 = 9", "answer": "3"},
        {"question": "Solve x + 4 = 7", "answer": "3"},
    ])
    monkeypatch.setattr(
        app_module, "check_quiz_answer",
        lambda expected, given: str(expected) == str(given).strip())
    with client.session_transaction() as sess:
        sess["user_id"] = "quiz-student"
        sess["saathi_class"] = 8
    assert client.post("/practice/start", data={
        "topic": "arithmetic", "difficulty": "easy"}).status_code == 200
    response = client.post("/practice/submit", data={
        "answer_0": "3", "answer_1": "wrong", "time_taken": "12"})
    assert response.status_code == 200
    profile = si.learning_profile("quiz-student")
    assert profile["assessed"] == 2
    assert sum(row["correct"] for row in profile["topics"]) == 1
    assert sum(row["incorrect"] for row in profile["topics"]) == 1


def test_chapter_test_records_authenticated_grade_outcomes(
        client, tmp_path, monkeypatch):
    import app as app_module
    _db(tmp_path, monkeypatch)
    monkeypatch.setattr(app_module, "generate_test", lambda cls, topic, seed=None: [
        {"question": "Find area of a triangle", "answer": "12"},
        {"question": "Find area of a rectangle", "answer": "20"},
    ])
    monkeypatch.setattr(app_module, "worked_steps",
                        lambda item: ["Verified generated working"])
    monkeypatch.setattr(
        app_module, "check_test_answer",
        lambda item, given: str(given).strip() == str(item["answer"]))
    with client.session_transaction() as sess:
        sess["user_id"] = "chapter-test-student"
    started = client.post("/test/start", json={
        "class_num": 8, "topic": "arithmetic"})
    assert started.status_code == 200
    test_id = started.get_json()["test_id"]
    submitted = client.post("/test/submit", json={
        "test_id": test_id, "answers": ["12", "wrong"], "time_taken": 20})
    assert submitted.status_code == 200
    profile = si.learning_profile("chapter-test-student")
    assert profile["assessed"] == 2
    assert sum(row["correct"] for row in profile["topics"]) == 1
    assert sum(row["incorrect"] for row in profile["topics"]) == 1


def test_board_test_records_authenticated_grade_outcomes(
        client, tmp_path, monkeypatch):
    import app as app_module
    _db(tmp_path, monkeypatch)
    chapter = {"slug": "area", "title": "Area", "topic": "geometry"}
    monkeypatch.setattr(app_module, "get_chapter",
                        lambda cls, slug: chapter if cls == 8 else None)
    monkeypatch.setattr(app_module, "generate_chapter_questions",
                        lambda topic, seed=None: [
                            {"question": "Area of triangle", "answer": 12},
                            {"question": "Area of rectangle", "answer": 20},
                        ])
    monkeypatch.setattr(
        app_module, "check_quiz_answer",
        lambda expected, given: str(expected) == str(given).strip())
    with client.session_transaction() as sess:
        sess["user_id"] = "board-test-student"
    started = client.post("/board/test/start", data={
        "class_num": "8", "slug": "area"})
    assert started.status_code == 200
    test_id = started.get_data(as_text=True)
    # The hidden test id is rendered into the form; use the route's session
    # value as a browser would submit it.
    with client.session_transaction() as sess:
        actual_id = sess["board_test"]["test_id"]
    submitted = client.post("/board/test/submit", data={
        "test_id": actual_id, "answer_0": "12", "answer_1": "wrong"})
    assert submitted.status_code == 200
    profile = si.learning_profile("board-test-student")
    assert profile["assessed"] == 2
    assert sum(row["correct"] for row in profile["topics"]) == 1
    assert sum(row["incorrect"] for row in profile["topics"]) == 1


def test_full_paper_records_only_settled_marks_in_persistent_progress(
        client, tmp_path, monkeypatch):
    import app as app_module
    import papers_data
    import full_paper
    _db(tmp_path, monkeypatch)
    paper = {
        "id": "phase5-synthetic",
        "class_num": 10,
        "board": "CBSE",
        "year": 2025,
        "questions": [
            {"question": "Solve 2x + 3 = 9", "chapter": "algebra",
             "marks": 1},
            {"question": "Find triangle area", "chapter": "geometry",
             "marks": 1},
        ],
    }
    monkeypatch.setattr(papers_data, "get_paper",
                        lambda paper_id: paper if paper_id == paper["id"] else None)
    monkeypatch.setattr(papers_data, "paper_display_marks", lambda _paper: 2)
    monkeypatch.setattr(papers_data, "chapter_title",
                        lambda _cls, chapter: chapter.title())
    monkeypatch.setattr(full_paper, "duration_for", lambda _paper, override=None: 60)
    monkeypatch.setattr(full_paper, "attempt_view", lambda *args: {})
    monkeypatch.setattr(app_module, "render_template",
                        lambda template, **context: "rendered")
    monkeypatch.setattr(full_paper, "grade_attempt", lambda _paper, _answers: {
        "rows": [
            {"question": "Solve 2x + 3 = 9", "expected": "3",
             "given": "3", "chapter": "algebra", "status": "correct",
             "settled": True, "marks": 1},
            {"question": "Find triangle area", "expected": "12",
             "given": "", "chapter": "geometry", "status": "self",
             "settled": False, "marks": 1},
        ],
        "summary": {"total_questions": 2, "total_marks": 2,
                    "score_marks": 1, "checked_marks": 1,
                    "counts": {"correct": 1, "wrong": 0,
                               "unattempted": 0, "self": 1}},
    })
    with client.session_transaction() as sess:
        sess["user_id"] = "full-paper-student"
    assert client.post(
        "/papers/phase5-synthetic/attempt/start").status_code == 200
    response = client.post(
        "/papers/phase5-synthetic/attempt/submit",
        data={"answer_0": "3", "answer_1": ""})
    assert response.status_code == 200
    profile = si.learning_profile("full-paper-student")
    assert profile["assessed"] == 1
    runs = si.list_assessment_runs("full-paper-student")
    assert len(runs) == 1
    assert runs[0]["source"] == "Full Paper (auto-checked marks)"
    assert runs[0]["score"] == 1
    assert runs[0]["total"] == 1


def test_personal_api_responses_are_not_cacheable(client):
    response = client.get("/api/learning/recommendations")
    assert response.headers["Cache-Control"] == "private, no-store, max-age=0"
    assert response.headers["Vary"] == "Cookie"



def test_chat_memory_query_uses_account_chat_recency_index(tmp_path, monkeypatch):
    import sqlite3
    path = _db(tmp_path, monkeypatch)
    si.record_turn("owner", "Solve 2x + 3 = 9",
                   {"answer": "x = 3"}, chat_id="chat-a", now=1)
    conn = sqlite3.connect(str(path))
    try:
        plan = conn.execute(
            "EXPLAIN QUERY PLAN SELECT topic,question,answer "
            "FROM student_learning_events WHERE user_id=? AND chat_id=? "
            "ORDER BY created_at DESC LIMIT ?",
            ("owner", "chat-a", 5)).fetchall()
    finally:
        conn.close()
    assert any("idx_student_learning_user_chat_time" in str(row)
               for row in plan), plan


def test_signed_in_context_restore_keeps_long_question_conditions(
        tmp_path, monkeypatch):
    from flask import Flask, session
    from api import _ctx_record, _ctx_turns

    _db(tmp_path, monkeypatch)
    app = Flask("ganitra-long-context-memory")
    app.secret_key = "test-only"
    question = ("A tank initially contains 120 litres. " +
                "The tank loses 5 litres each hour. " * 20)
    with app.test_request_context("/api/solve"):
        session["user_id"] = "long-context-student"
        _ctx_record("c91", question, {
            "answer": "After 4 hours, 100 litres remain.",
            "type": "math", "op": "linear",
        })
        restored = _ctx_turns("c91")
    assert restored[-1]["q"] == question[:800]
    assert "120 litres" in restored[-1]["q"]
    assert "5 litres each hour" in restored[-1]["q"]



def test_topic_difficulty_uses_recent_graded_attempts_only(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    assert si.topic_difficulty("adaptive", "algebra")["difficulty"] == "easy"
    # Ordinary answered turns are not graded attempts.
    si.record_turn("adaptive", "Solve 2x + 3 = 9", {"answer": "x = 3"})
    assert si.topic_difficulty("adaptive", "algebra")["attempts"] == 0
    for i in range(3):
        si.record_assessment("adaptive", "Solve linear equation",
                             is_correct=True, now=i + 1)
    assert si.topic_difficulty("adaptive", "algebra")["difficulty"] == "hard"
    for i in range(3):
        si.record_assessment("adaptive", "Solve polynomial equation",
                             is_correct=False, now=i + 10)
    result = si.topic_difficulty("adaptive", "algebra")
    assert result["difficulty"] == "easy"
    assert result["attempts"] == 5


def test_learning_insights_separate_mistakes_from_improvement(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    for i in range(10):
        si.record_assessment("trend", "Solve linear equation",
                             is_correct=False, now=i + 1)
    for i in range(10):
        si.record_assessment("trend", "Solve linear equation",
                             is_correct=True, now=i + 11)
    data = si.learning_insights("trend")
    assert data["assessed"] == 20
    assert data["progress"]["trend"] == "improving"
    assert data["progress"]["recent_accuracy"] == 1.0
    assert data["mistake_history"] == [
        {"topic": "algebra", "incorrect_attempts": 10}
    ]


@pytest.mark.parametrize("class_num", [3, 4, 5, 11, 12])
def test_adaptive_practice_uses_verified_curriculum_for_all_school_bands(
        tmp_path, monkeypatch, class_num):
    _db(tmp_path, monkeypatch)
    result = si.generate_adaptive_practice(
        "student", student_class=class_num, count=3, seed=21)
    assert result["status"] == "ok"
    assert result["student_class"] == class_num
    assert result["items"]
    assert len(result["items"]) <= 3
    for item in result["items"]:
        assert item["class_num"] == class_num
        assert item["question"]
        assert item["answer"]
        assert item["source"] == "verified_curriculum_starter"
        assert item["verified"] is True


def test_adaptive_practice_rejects_invalid_class(tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    result = si.generate_adaptive_practice("student", student_class=13)
    assert result["status"] == "unsupported_class"
    assert result["items"] == []


def test_unknown_weak_topic_uses_same_class_curriculum_not_generic_mix(
        tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    for i in range(3):
        si.record_assessment("student", "Find derivative of x squared",
                             is_correct=False, now=i + 1)
    result = si.generate_adaptive_practice(
        "student", student_class=12, count=2, seed=4)
    assert result["status"] == "ok"
    assert all(item["class_num"] == 12 for item in result["items"])
    assert all(item["source"] == "verified_curriculum_starter"
               for item in result["items"])


def test_adaptive_practice_uses_verified_weak_topic_builder(
        tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    for i in range(3):
        si.record_assessment("student", "Solve linear equation",
                             is_correct=False, now=i + 1)
    import weak_practice
    seen = {}
    def fake_build(mistakes, cls, count=5, seed=None,
                   difficulty_by_topic=None):
        seen.update(difficulty_by_topic or {})
        return {
            "items": [{"topic": "algebra", "question": "Solve 2x=4",
                       "answer": "2", "checker": "exact"}],
            "plan": [{"topic": "algebra", "allocated": 1, "served": 1}],
            "general": False,
        }
    monkeypatch.setattr(weak_practice, "build_weak_set", fake_build)
    result = si.generate_adaptive_practice("student", student_class=9)
    assert result["status"] == "ok"
    assert seen["algebra"] == "easy"
    assert result["student_class"] == 9



def test_personalized_practice_api_is_authenticated_and_class_aware(
        client, tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    assert client.post("/api/learning/practice", json={}).status_code == 401
    with client.session_transaction() as sess:
        sess["user_id"] = "practice-api"
        sess["saathi_class"] = 5
    response = client.post("/api/learning/practice", json={"count": 3})
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["ok"] is True
    # Classes 3–5 use verified, class-matched curriculum starters
    # until the exact-question generator covers those grades.
    assert payload["status"] == "ok"
    assert len(payload["items"]) == 3
    assert all(item["class_num"] == 5
               and item["source"] == "verified_curriculum_starter"
               and item["verified"] is True
               for item in payload["items"])



def test_practice_generator_exposes_class_preserving_difficulty_tiers():
    import practice_gen
    easy = practice_gen.generate_question(9, "algebra", seed=17,
                                          difficulty="easy")
    hard = practice_gen.generate_question(9, "algebra", seed=17,
                                          difficulty="hard")
    assert easy["class_num"] == hard["class_num"] == 9
    assert easy["difficulty"] == "easy"
    assert hard["difficulty"] == "hard"
    assert easy["params"] != hard["params"] or easy["kind"] != hard["kind"]


def test_mistake_history_is_lifetime_while_progress_is_recent_window(
        tmp_path, monkeypatch):
    _db(tmp_path, monkeypatch)
    for i in range(25):
        si.record_assessment("history", "Solve linear equation",
                             is_correct=False, now=i + 1)
    for i in range(10):
        si.record_assessment("history", "Solve linear equation",
                             is_correct=True, now=i + 30)
    data = si.learning_insights("history")
    assert data["mistake_history"][0]["incorrect_attempts"] == 25
    assert data["progress"]["recent_accuracy"] == 1.0
    assert data["progress"]["trend"] == "improving"


def test_chat_step_check_verdicts_are_saved_as_assessments(tmp_path, monkeypatch):
    from flask import Flask, session
    from api import _ctx_record
    _db(tmp_path, monkeypatch)
    app = Flask("step-check-assessment-test")
    app.secret_key = "test-only"
    with app.test_request_context("/api/solve"):
        session["user_id"] = "step-student"
        session["saathi_class"] = 9
        _ctx_record("chat-1", "Solve 2x=8", {"type": "step_check",
            "fallback_kind": "step_check", "_learning_assessment": {"correct": True}})
        _ctx_record("chat-1", "Solve x+3=7", {"type": "step_check",
            "fallback_kind": "step_check", "_learning_assessment": {"correct": False}})
        _ctx_record("chat-1", "Solve x+1=2", {"type": "step_check",
            "fallback_kind": "step_check"})
    profile = si.learning_profile("step-student")
    assert profile["assessed"] == 2
    assert sum(t["correct"] for t in profile["topics"]) == 1
    assert sum(t["incorrect"] for t in profile["topics"]) == 1


def test_admin_analytics_requires_allowlisted_account(client, monkeypatch):
    monkeypatch.setenv("GANITRA_ADMIN_USER_IDS", "admin-1")
    assert client.get("/api/admin/analytics").status_code == 401
    with client.session_transaction() as sess:
        sess["user_id"] = "student-1"
    assert client.get("/api/admin/analytics").status_code == 403
    assert client.get("/admin/analytics").status_code == 403
    with client.session_transaction() as sess:
        sess["user_id"] = "admin-1"
    assert client.get("/api/admin/analytics").status_code == 200
    assert client.get("/admin/analytics").status_code == 200


def test_api_brain_history_injects_account_profile_without_cross_chat_turns(
        client, monkeypatch):
    import api
    from flask import session

    monkeypatch.setattr(api, "_ctx_turns", lambda chat_key: [
        {"q": "This chat question", "a": "This chat answer",
         "t": "", "op": "", "topic": "general_maths"},
    ])
    monkeypatch.setattr(si, "learning_insights", lambda user_id: {
        "assessed": 4,
        "weak_topics": [{
            "topic": "fractions", "attempts": 4, "accuracy": 0.25,
        }],
        "mistake_types": [{"type": "sign_error", "count": 2}],
    })
    with client.application.test_request_context("/"):
        session["user_id"] = "student-a"
        history = api._brain_history("chat-7")

    assert history[0]["_ganitra_learning_profile"]["weak_topics"] == [{
        "topic": "fractions", "attempts": 4, "accuracy": 0.25,
    }]
    assert history[0]["_ganitra_learning_profile"]["mistake_types"] == [{
        "type": "sign_error", "count": 2,
    }]
    assert history[1] == {
        "q": "This chat question", "a": "This chat answer",
        "t": "", "op": "", "topic": "general_maths",
    }
