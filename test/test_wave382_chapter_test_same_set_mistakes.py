"""Wave 382: Chapter Test — dikhaye sawal aur grading same set,
mistakes save.

Jad: ek hi session slot me pura set tha; dusre tab / double-tap
Start ne use overwrite kiya toh pehla paper dusre set par grade
ho gaya. Ab har test ka apna test_id + seed hai, grading seed se
wahi set banati hai, unknown id par grade hi nahi hota. Mistakes
signed-in student ke liye DB me bhi save hoti hain (cookie badi
hone par browser Set-Cookie gira deta tha, mistakes gayab).
"""
import re

import pytest

import accounts
import test_mode


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    c = app.test_client()
    resp = c.post("/signup", data={
        "name": "W382 Tester", "username": "w382tester",
        "email": "w382@test.example", "class": "9",
        "board": "CBSE", "password": "w382-test-pass",
        "confirm": "w382-test-pass"})
    assert resp.status_code == 302
    return c


def _start(client, topic="algebra"):
    resp = client.post("/test/start", json={
        "class_num": 9, "topic": topic})
    assert resp.status_code == 200
    return resp.get_json()


def _answers_for(client, test_id):
    with client.session_transaction() as sess:
        entry = sess["topic_tests"][test_id]
    items = test_mode.generate_test(
        entry["class_num"], entry["topic"], seed=entry["seed"])
    return items


def test_two_tabs_grade_their_own_set(client):
    first = _start(client, "algebra")
    second = _start(client, "geometry")
    assert first["test_id"] != second["test_id"]
    # Pehle tab ka paper ab bhi apne hi set par grade ho.
    items = _answers_for(client, first["test_id"])
    assert [q["question"] for q in first["questions"]] == [
        it["question"] for it in items]
    resp = client.post("/test/submit", json={
        "test_id": first["test_id"],
        "answers": [it["answer"] for it in items]})
    data = resp.get_json()
    assert data["ok"] is True and data["score"] == 10
    assert [r["question"] for r in data["rows"]] == [
        q["question"] for q in first["questions"]]
    # Dusra test ab bhi zinda hai.
    items2 = _answers_for(client, second["test_id"])
    resp = client.post("/test/submit", json={
        "test_id": second["test_id"],
        "answers": [it["answer"] for it in items2]})
    assert resp.get_json()["score"] == 10


def test_unknown_test_id_never_grades_another_set(client):
    _start(client)
    resp = client.post("/test/submit", json={
        "test_id": "deadbeefdeadbeef", "answers": ["1"] * 10})
    assert resp.status_code == 400
    assert resp.get_json()["error"] == "test_expired"


def test_session_holds_seed_not_items(client):
    _start(client)
    with client.session_transaction() as sess:
        assert "items" not in sess["topic_test"]
        assert sess["topic_test"]["seed"]


def test_wrong_answers_saved_to_db_and_survive_cookie_loss(client):
    started = _start(client)
    items = _answers_for(client, started["test_id"])
    resp = client.post("/test/submit", json={
        "test_id": started["test_id"],
        "answers": ["not-a-number"] * 10})
    assert resp.get_json()["score"] == 0
    with client.session_transaction() as sess:
        user_id = sess["user_id"]
        # Cookie gaya: session mistakes saaf, DB wali bachi rahein.
        sess.pop("mistakes", None)
    saved = accounts.list_mistakes(user_id)
    assert {m["question"] for m in saved} == {
        it["question"] for it in items}
    page = client.get("/mistakes").get_data(as_text=True)
    for it in items[:3]:
        assert it["question"] in page


def test_board_test_two_tabs_grade_their_own_set(client):
    def start_board():
        resp = client.post("/board/test/start", data={
            "class_num": "10", "slug": "circles"})
        html = resp.get_data(as_text=True)
        test_id = re.search(
            r'name="test_id" value="([0-9a-f]+)"', html).group(1)
        questions = re.findall(
            r"<strong>Q\d+\.</strong> ([^<]+)</p>", html)
        return test_id, [q.strip() for q in questions]

    first_id, first_qs = start_board()
    second_id, _ = start_board()
    assert first_id != second_id and first_qs
    with client.session_transaction() as sess:
        entry = sess["board_tests"][first_id]
    from board_quiz import generate_chapter_questions
    items = generate_chapter_questions(
        entry["topic"], seed=entry["seed"])
    assert [it["question"] for it in items] == first_qs
    form = {"test_id": first_id}
    for i, it in enumerate(items):
        form[f"answer_{i}"] = str(it["answer"])
    resp = client.post("/board/test/submit", data=form)
    html = resp.get_data(as_text=True)
    assert resp.status_code == 200
    for q in first_qs:
        assert q in html
