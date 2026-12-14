"""Regression tests for the conservative DQI pre-solver analysis."""
from question_understanding import analyze_question


def test_hinglish_intent_and_language_are_extracted():
    d = analyze_question("2x + 3 = 7 solve karo")
    assert d["intent"] == "solve"
    assert d["language_hint"] == "hinglish"
    assert d["numbers"] == ["2", "3", "7"]
    assert d["safe_to_route"] is True


def test_explicit_conditions_are_preserved_verbatim():
    d = analyze_question("Find x, where x > 0 and x is an integer")
    assert d["conditions"] == ["Find x, where x > 0 and x is an integer"]
    assert d["normalized_text"] == "Find x, where x > 0 and x is an integer"


def test_multiple_questions_split_on_strong_boundaries_only():
    d = analyze_question("1) 2+2=?\n2) 3*4=?")
    assert d["question_count"] == 2
    assert len(d["subquestions"]) == 2


def test_comma_separated_data_is_not_split_into_questions():
    d = analyze_question("Find mean of 2, 4, 6, 8")
    assert d["question_count"] == 1


def test_incomplete_relation_requests_clarification():
    d = analyze_question("Solve x + 3 =")
    assert d["needs_clarification"] is True
    assert d["safe_to_route"] is False
    assert "unfinished_relation" in d["ambiguity_codes"]


def test_low_ocr_confidence_is_explicit_not_silently_trusted():
    d = analyze_question("2x + 3 = 7", source="handwriting",
                         ocr_confidence=42)
    assert "low_ocr_confidence" in d["ambiguity_codes"]
    assert d["needs_clarification"] is True


def test_unknown_intent_is_not_itself_ambiguous():
    d = analyze_question("A train travels 60 km in 2 hours")
    assert d["intent"] == "unknown"
    assert d["safe_to_route"] is True


def test_surface_normalisation_preserves_math_meaning():
    d = analyze_question("3 × 4 − 2 = 10")
    assert d["normalized_text"] == "3 * 4 - 2 = 10"


def test_non_string_and_oversized_input_are_bounded():
    assert analyze_question(None)["question_count"] == 0
    d = analyze_question("x" * 9000)
    assert len(d["original_text"]) == 8000


def test_http_endpoint_returns_structured_question_reading(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "dqi.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path))
    from app import create_app
    app = create_app()
    app.config.update(TESTING=True)
    response = app.test_client().post(
        "/api/question-understanding",
        json={"question": "Find x where x > 0", "source": "handwriting",
              "ocr_confidence": 91})
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["ok"] is True
    assert payload["analysis"]["intent"] == "unknown"
    assert payload["analysis"]["source"] == "handwriting"
    assert payload["analysis"]["conditions"] == ["Find x where x > 0"]


def test_http_endpoint_rejects_empty_and_oversized_questions(tmp_path,
                                                              monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "dqi2.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path))
    from app import create_app
    app = create_app()
    app.config.update(TESTING=True)
    client = app.test_client()
    empty = client.post("/api/question-understanding", json={"question": " "})
    long = client.post("/api/question-understanding",
                       json={"question": "x" * 8001})
    assert empty.status_code == 400
    assert long.status_code == 413
