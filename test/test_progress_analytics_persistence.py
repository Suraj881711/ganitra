"""Persistent progress analytics: question timestamps and active study time."""
import accounts
import chats
import progress
import study_tracking


def _user(name):
    uid, _ = accounts.create_user(
        name.lower().replace(" ", "."),
        "10", "CBSE", 10, "progress-test-pass",
        "", "", "", email=name.lower().replace(" ", ".") + "@example.test")
    return uid


def test_study_heartbeats_are_persistent_capped_and_account_scoped(
        tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "study.db"))
    first = _user("Study First")
    second = _user("Study Second")
    key = "tab_session_key_0001"

    initial = study_tracking.heartbeat(first, key, now=1000)
    assert initial == {"study_seconds": 0, "study_minutes": 0}
    active = study_tracking.heartbeat(first, key, now=1060)
    assert active == {"study_seconds": 60, "study_minutes": 1}

    idle = study_tracking.heartbeat(first, key, now=1300)
    assert idle == {"study_seconds": 60, "study_minutes": 1}
    resumed = study_tracking.heartbeat(first, key, now=1360)
    assert resumed == {"study_seconds": 120, "study_minutes": 2}

    other = study_tracking.heartbeat(second, "tab_session_key_0002",
                                     now=1000)
    assert other == {"study_seconds": 0, "study_minutes": 0}
    assert study_tracking.summary(first)["study_seconds"] == 120
    assert study_tracking.summary(second)["study_seconds"] == 0


def test_chat_question_timestamps_are_stamped_and_preserved(
        tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "timestamps.db"))
    uid = _user("Timestamp Student")
    clock = {"now": 1700000000}
    monkeypatch.setattr(chats, "_now", lambda: clock["now"])
    chat = chats.create_chat(uid)
    saved = chats.save_chat(uid, chat["id"], [
        {"role": "user", "text": "2 + 2"},
        {"role": "bot", "data": {"answer": "4"}},
    ])
    first_stamp = saved["messages"][0]["created_at"]
    assert first_stamp == 1700000000

    clock["now"] = 1700000060
    saved = chats.save_chat(uid, chat["id"], [
        {"role": "user", "text": "2 + 2"},
        {"role": "bot", "data": {"answer": "4", "detail": "verified"}},
        {"role": "user", "text": "3 + 3"},
    ])
    assert saved["messages"][0]["created_at"] == first_stamp
    assert saved["messages"][2]["created_at"] == 1700000060


def test_progress_uses_question_timestamps_and_persists_minutes(
        tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "combined.db"))
    uid = _user("Progress Student")
    clock = {"now": 1700000000}
    monkeypatch.setattr(chats, "_now", lambda: clock["now"])
    chat = chats.create_chat(uid)
    chats.save_chat(uid, chat["id"], [
        {"role": "user", "text": "first question"},
        {"role": "bot", "data": {"answer": "first answer"}},
    ])
    clock["now"] = 1700000060
    chats.save_chat(uid, chat["id"], [
        {"role": "user", "text": "first question"},
        {"role": "bot", "data": {"answer": "first answer"}},
        {"role": "user", "text": "second question"},
        {"role": "bot", "data": {"answer": "second answer"}},
    ])
    study_tracking.heartbeat(uid, "tab_session_key_0003", now=1700000000)
    study_tracking.heartbeat(uid, "tab_session_key_0003", now=1700000060)

    record = progress.collect_progress(uid, now=1700000100)
    assert record["asked"] == 2
    assert record["study_seconds"] == 60
    assert record["study_minutes"] == 1
    assert [item["question"] for item in record["question_history"]] == [
        "second question", "first question"]
    assert [item["created_at"] for item in record["question_history"]] == [
        1700000060, 1700000000]
    counts = {item["label"]: item["count"] for item in record["weeks"]}
    assert sum(counts.values()) == 2


def test_heartbeat_endpoint_requires_login_and_valid_tab_key(
        tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "route.db"))
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    anonymous = app.test_client()
    assert anonymous.post("/api/progress/heartbeat",
                          json={"session_key": "tab_session_key_0004"}
                          ).status_code == 401

    uid = _user("Heartbeat Route")
    client = app.test_client()
    with client.session_transaction() as session:
        session["user_id"] = uid
    bad = client.post("/api/progress/heartbeat",
                      json={"session_key": "short"})
    assert bad.status_code == 400
    good = client.post("/api/progress/heartbeat",
                       json={"session_key": "tab_session_key_0004"})
    assert good.status_code == 200
    assert good.get_json()["study_seconds"] == 0
