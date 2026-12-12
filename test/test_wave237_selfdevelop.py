import os, self_develop as sd

def test_record_and_stats(tmp_path, monkeypatch):
    monkeypatch.setattr(sd, "QUEUE_FILE", str(tmp_path/"q.jsonl")) if hasattr(sd,"QUEUE_FILE") else None
    sd.record_failure("unique failure q 123", "unit")
    assert sd.queue_stats()["total"] >= 1

def test_learn_and_lookup():
    # Wave 351: only verified pairs are banked/served.
    assert sd.learn_verified("7+8 kya hai", "15", "test")
    assert sd.learned_lookup("7+8 kya hai") == "15"
    assert not sd.learn_verified("7+8 kya hai", "16", "test")
    assert not sd.learn_verified(
        "capital of France wave237", "Paris", "ai")
    assert sd.learned_lookup("bilkul alag sawal xyz") is None
