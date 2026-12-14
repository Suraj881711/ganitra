"""Evidence-based classification and persistence of student mistakes."""

import sqlite3

import accounts
import stepcheck
import student_intelligence as si


def test_step_checker_classifies_numeric_mistake_as_calculation_error():
    assert stepcheck._mistake_category("2 + 3 = 6") == "calculation_error"


def test_step_checker_classifies_sign_change_conservatively():
    assert stepcheck._mistake_category(
        "x = 3 - 2", "x = 3 + 2") == "sign_error"


def test_step_checker_classifies_explicit_wrong_formula():
    assert stepcheck._mistake_category(
        "Area formula = length + breadth",
        "Area = length * breadth") == "formula_error"


def test_step_checker_uses_procedural_or_unknown_when_evidence_is_weak():
    assert stepcheck._mistake_category(
        "2x = 8", "x = 8") == "procedural_error"
    assert stepcheck._mistake_category("I am stuck") == "unknown"


def test_first_wrong_step_metadata_is_attached_to_student_verdict():
    result = stepcheck._result(
        {"answer": "x = 4"}, ["First step wrong"],
        is_correct=False,
        mistake=stepcheck._mistake_metadata(
            "2 + 3 = 6", lineno=2),
    )
    assert result["_learning_assessment"] == {
        "correct": False,
        "mistake_type": "calculation_error",
        "first_wrong_step": 2,
        "student_step": "2 + 3 = 6",
        "corrected_step": "",
    }


def test_mistake_evidence_persists_per_student_and_is_reported(tmp_path, monkeypatch):
    db = tmp_path / "learning.sqlite3"
    monkeypatch.setattr(accounts, "db_path", lambda: str(db))
    assert si.record_assessment(
        "student-a", "Solve 2x + 3 = 11", is_correct=False,
        mistake_type="sign_error",
        mistake_evidence="2x = 11 + 3",
        corrected_step="2x = 8",
        now=10,
    )
    insights = si.learning_insights("student-a")
    assert insights["mistake_types"] == [{"type": "sign_error", "count": 1}]
    assert si.learning_insights("student-b")["mistake_types"] == []


def test_existing_learning_database_gets_additive_mistake_columns(tmp_path, monkeypatch):
    db = tmp_path / "legacy.sqlite3"
    monkeypatch.setattr(accounts, "db_path", lambda: str(db))
    conn = sqlite3.connect(db)
    conn.execute("""
        CREATE TABLE student_learning_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            chat_id TEXT NOT NULL DEFAULT '',
            topic TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL DEFAULT '',
            student_class INTEGER,
            outcome TEXT NOT NULL DEFAULT 'answered',
            created_at REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

    conn = si._connect()
    try:
        columns = {row["name"] for row in conn.execute(
            "PRAGMA table_info(student_learning_events)")}
    finally:
        conn.close()
    assert {"mistake_type", "mistake_evidence", "corrected_step"} <= columns


def test_student_receives_root_cause_explanation_in_roman_hindi():
    result = stepcheck._mistake(
        {"answer": "5"}, stepcheck._STR["roman"],
        1, "2 + 3 = 6", None)
    assert any("Is line ka hisaab" in line for line in result["steps"])
    assert result["_learning_assessment"]["mistake_type"] == "calculation_error"
