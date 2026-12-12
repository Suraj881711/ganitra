"""Wave 378: composer Choose File boxes + robot overlap + idle thinking.

Suraj (12 Dec 2026): composer me Choose File boxes dikh rahe,
textbox sliver, send bahar; robot bubble par overlap; idle
par thinking.

Jad: .visually-hidden-input sirf style.css me tha. Sheet
slow/fail/stale ho toh teenon native file inputs flex me
ghuskar textarea ko sliver kar dete aur send ko pill se
bahar dhakel dete the. Robot pop header ke neeche
(padding-top 118px) bubble wale hisse me khulta tha.
Restore loading bhi chat_thinking ("Ganitra is thinking")
bolta tha, chahe koi sawal chal hi na raha ho.

Fix: critical composer/robot rules page ke inline CSS me
bhi (stylesheet twin ke saath), robot pop header band me,
restore label neutral "Loading your chat…", safety timeout
par loading node bhi remove. Design/icons/menu same.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
I18N = (ROOT / "i18n.py").read_text(encoding="utf-8")


def test_file_inputs_never_break_composer_without_stylesheet():
    # Inline critical rule: sheet mile ya na mile, inputs
    # 1px absolute rahenge, flex me jagah nahi lenge.
    assert "body.chat-page .chat-bar .visually-hidden-input{" \
        "position:absolute!important" in INDEX
    assert "width:1px!important;height:1px!important" in INDEX
    assert "opacity:0!important" in INDEX
    assert "pointer-events:none!important" in INDEX
    # Textarea bachi hui poori jagah lega, sliver nahi hoga;
    # tools/send apni fixed jagah par pill ke andar rahenge.
    assert "body.chat-page .chat-bar{display:flex!important;" \
        "flex-wrap:nowrap!important" in INDEX
    assert "body.chat-page .chat-bar textarea{flex:1 1 auto!important;" \
        "width:auto!important;min-width:0!important" in INDEX
    assert "body.chat-page .chat-bar-tools{position:relative!important;" \
        "display:flex!important;flex:0 0 auto!important" in INDEX
    # Teenon inputs wahi class use karte rahenge (picker
    # programmatic click se khulta rahega, display:none nahi).
    assert INDEX.count('class="visually-hidden-input"') == 3
    assert ".visually-hidden-input{display:none" not in INDEX
    # Stylesheet twin bhi maujud hai.
    assert "body.chat-page .chat-bar .visually-hidden-input {" in CSS
    assert "flex: 1 1 auto; width: auto; min-width: 0;" in CSS


def test_robot_never_overlaps_bubble():
    # Header robot apne circle ke andar band; natural-size
    # image bahar nikal kar bubble par nahi aayegi.
    assert "body.chat-page .chat-header .mascot-buddy{" \
        "overflow:hidden!important" in INDEX
    assert "body.chat-page .chat-header .mascot-buddy img{" \
        "display:block!important;width:100%!important;" \
        "height:100%!important" in INDEX
    # Pop header band (8px top) me khulega, purani 118px
    # wali bubble-wali jagah par nahi; click bhi paar.
    assert "padding:8px 14px 0!important" in INDEX
    assert "padding:118px" not in INDEX
    assert "padding-top:102px" not in INDEX
    assert "body.chat-page .mascot-pop{position:fixed!important;" \
        "inset:0!important" in INDEX
    assert "body.chat-page .mascot-pop.show{visibility:visible!important;" \
        "opacity:1!important;pointer-events:none!important}" in INDEX
    assert "padding: 8px 14px 0;" in CSS


def test_idle_restore_never_says_thinking():
    # Restore loading neutral hai; thinking sirf asli
    # typing template (sawal chalne par) me rahega.
    assert '<div>{{ t.chat_loading }}</div>' in INDEX
    assert INDEX.count("{{ t.chat_thinking }}") == 1
    assert 'id="typing-template"' in INDEX
    # Restoring class na ho toh loading kabhi nahi dikhega,
    # aur safety timeout node ko bhi hata deta hai.
    assert "html:not(.chat-restoring) #chat-loading{" \
        "display:none!important}" in INDEX
    assert 'var loading = document.getElementById("chat-loading");' \
        in INDEX
    assert "if (loading) loading.remove();" in INDEX
    # Label fixed system status hai: har language me wahi
    # English line (Wave 139), system keys me pinned.
    assert I18N.count('"chat_loading": "Loading your chat…",') == 6
    assert '"chat_thinking", "chat_solving", "chat_loading",' in I18N


def test_cache_pins_bumped():
    base = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
    sw = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")
    assert "v='73'" in base
    assert "/static/style.css?v=73" in sw
    assert "ganitra-static-v47" in sw
