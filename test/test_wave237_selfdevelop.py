import os, self_develop as sd

def test_record_and_stats(tmp_path, monkeypatch):
    monkeypatch.setattr(sd, "QUEUE_FILE", str(tmp_path/"q.jsonl")) if hasattr(sd,"QUEUE_FILE") else None
    sd.record_failure("unique failure q 123", "unit")
    assert sd.queue_stats()["total"] >= 1

def test_learn_and_lookup():
    sd.learn_verified("7+8 kya hai wave237", "15", "test")
    assert sd.learned_lookup("7+8 kya hai wave237") == "15"
    assert sd.learned_lookup("bilkul alag sawal xyz") is None
