"""Wave 359: attach/keyboard overlap + existing-chat loading flash.

User check (12 Dec 2026): attach popup open karke ∑ dabane par
popup keyboard ke tabs dhak deta tha; Escape se attach band nahi
hota tha. Purani chat khulte time pehle greeting flash hota tha,
phir history aati thi.
"""
from pathlib import Path

INDEX = (Path(__file__).resolve().parent.parent
         / "templates" / "index.html").read_text(encoding="utf-8")


def test_keyboard_open_closes_attach_menu():
    # ∑ aur emoji dono raaste attach band karke khulte hain
    assert "function closeAttach()" in INDEX
    assert "closeAttach();panel.hidden=false" in INDEX
    assert 'closeAttach();cur="emoji";panel.hidden=false' in INDEX
    # aria-expanded bhi sahi ho jata hai
    assert 'fb.setAttribute("aria-expanded","false")' in INDEX


def test_attach_still_closes_keyboard_and_escape_closes_attach():
    # purana ulta raasta (attach khule toh keyboard band) barkarar
    assert 'kb.querySelector("[data-mkb-close]")' in INDEX
    assert 'if (ev.key === "Escape") closeAttachMenu();' in INDEX


def test_existing_chat_shows_loading_not_greeting_flash():
    # paint se pehle faisla + greeting chhupa, loading dikha
    assert 'classList.add("chat-restoring")' in INDEX
    assert "html.chat-restoring .chat-empty{display:none!important}" in INDEX
    assert "html.chat-restoring #chat-loading{display:block}" in INDEX
    assert 'id="chat-loading"' in INDEX
    # sirf signed-in purani chat par; nayi chat/guest par nahi
    assert 'if (params.get("new")) return;' in INDEX
    assert "if (!wanted && !last) return;" in INDEX
    # safety timeout: loading kabhi atka nahi rahega
    assert "}, 8000);" in INDEX


def test_restore_finish_paths_clear_loading():
    assert "function finishChatRestore()" in INDEX
    # history aayi, khaali chat, fail — teeno par loading hat-ta hai
    assert INDEX.count("finishChatRestore();") >= 6
