"""Wave 380: Learn step by step internet-error + Recents generic."""
import pathlib

import chats

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")


def _chat(messages):
    return chats._row_to_chat(
        {"id": 1, "title": "", "created_at": 0, "updated_at": 0,
         "messages_json": __import__("json").dumps(messages)})


def test_recents_skips_learn_label():
    c = _chat([
        {"role": "user", "text": "2x + 3 = 11 solve karo"},
        {"role": "bot", "data": {"result": {"answer": "x = 4"}}},
        {"role": "user", "text": "Learn step by step"},
    ])
    assert c["last_question"] == "2x + 3 = 11 solve karo"
    assert c["title"] == "2x + 3 = 11 solve karo"


def test_recents_skips_chip_and_samjhao():
    for label in ("Give one more example", "samjhao",
                  "सीखकर हल करो", "Full solution"):
        c = _chat([
            {"role": "user", "text": "12 aur 18 ka HCF"},
            {"role": "user", "text": label},
        ])
        assert c["last_question"] == "12 aur 18 ka HCF", label


def test_real_question_with_step_by_step_kept():
    c = _chat([{"role": "user",
                "text": "12 aur 18 ka HCF step by step batao"}])
    assert c["last_question"] == "12 aur 18 ka HCF step by step batao"


def test_followup_fetch_honest_errors():
    seg = INDEX.split("function sendFollowup", 1)[1][:4000]
    assert "followupFetch" in seg
    assert "ganitraServerError" in seg
    assert "navigator.onLine === false" in seg
    assert "CHAT.serverSlow" in seg
    assert "followupFetch(true)" in seg  # ek auto-retry
