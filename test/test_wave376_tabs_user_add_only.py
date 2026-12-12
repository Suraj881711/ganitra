"""Wave 376: tab sirf user add kare tabhi (Suraj, 12 Dec 2026).

"new tab jab hona chahiye jab user add karega tab hi add hona
chahiye naa ke apne aap add nhi hona chahiye"

Jad: openChat har chat khulne par ensureTab bula raha tha —
home auto-open, Recents click, New chat, sab My Tabs me apne
aap tab jod dete the. New chat aur New Tab ek hi raasta
(/?new=1) tha.

Fix: New chat = /?new=1 + ganitra:new-chat (tab nahi);
New Tab = /?newtab=1 + ganitra:new-tab (tab add). openChat
sirf addTab par ensureTab, warna sirf title taaza. Purani
auto tabs saaf: v2 key + purani keys delete + sirf
userAdded wale tab. Restore click user ka add hai.
Design/menu/icons same.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
MENU = (ROOT / "templates" / "_menu.html").read_text(encoding="utf-8")


def test_new_chat_and_new_tab_are_separate_paths():
    # New chat: tab nahi. New Tab: alag newtab raasta.
    assert '<a href="/?new=1" id="menu-my-chats">' in MENU
    assert '<a href="/?newtab=1" class="menu-new-chat" id="menu-new-chat">' in MENU
    assert '? "ganitra:new-tab" : "ganitra:new-chat"' in MENU
    assert 'document.addEventListener("ganitra:new-tab"' in INDEX
    assert "createChatTab(false)" in INDEX
    assert "createChatTab(true)" in INDEX
    assert "if (wantNewTab) { newChat(true); return; }" in INDEX
    assert "if (wantNew) { newChat(false); return; }" in INDEX


def test_opening_chat_never_auto_adds_tab():
    # openChat me ensureTab sirf addTab ke andar
    assert "function openChat(id, title, addTab)" in INDEX
    assert "if (addTab) {\n              ensureTab(chatId" in INDEX
    assert "setTabTitle(chatId, title || firstUser);" in INDEX
    # createChatTab me bhi sirf addTab par
    assert "if (addTab) {\n                ensureTab(d.chat.id" in INDEX
    # ensureTab ke kul 2 call-site, dono addTab-gated
    assert INDEX.count("ensureTab(") == 3  # 1 definition + 2 gated calls


def test_old_auto_tabs_cleaned():
    for src in (INDEX, MENU):
        assert 'removeItem("ganitra-open-tabs")' in src
        assert 'removeItem("ganitra-closed-tabs")' in src
        assert "ganitra-open-tabs-v2" in src
        # purani key par ab kuch likha/padha nahi jata
        assert 'setItem(\n            "ganitra-open-tabs",' not in src
        assert 'getItem("ganitra-open-tabs")' not in src
    # sirf user ke add kiye tab hi bachege
    assert "return t && t.id && t.userAdded;" in INDEX
    assert "return t && t.id && t.userAdded;" in MENU
    assert "openTabs.push({ id: id, userAdded: true," in INDEX


def test_restore_is_user_add_and_design_kept():
    assert "userAdded: true });" in MENU
    assert '"ganitra-closed-tabs-v2"' in MENU
    # design/order barkarar: My Tabs -> list (band) -> New Tab
    assert MENU.index('id="menu-my-tabs"') < MENU.index(
        'id="menu-tabs-list"') < MENU.index('id="menu-new-chat"')
    assert 'id="menu-tabs-list" hidden' in MENU
    assert ">New Tab</a>" in MENU and ">New chat</a>" in MENU
