"""Wave 361: Recents me pehle 6 history, phir More (Suraj, 12 Dec 2026).

"recent mai more kaa option daal do naa, jab 5-7 samane history
dikhani chahiye uske baad more daal do" — More dabane par baaki
puri history, Show less se wapas 6. Menu design/order/icons,
New chat/Recents ChatGPT style, old-chat click, active highlight,
empty-chat exclusion aur search behaviour barkarar.
"""
from pathlib import Path

MENU = (Path(__file__).resolve().parent.parent
        / "templates" / "_menu.html").read_text(encoding="utf-8")


def test_first_six_then_more():
    assert "var RECENTS_FIRST = 6;" in MENU
    assert "list.slice(0, RECENTS_FIRST)" in MENU
    assert "list.length > RECENTS_FIRST" in MENU
    assert 'recentsExpanded ? "Show less" : "More"' in MENU
    assert 'more.className = "menu-recents-more";' in MENU
    assert ".left-sidebar .menu-recents-more{" in MENU


def test_more_toggles_full_history_without_navigation():
    assert "recentsExpanded = !recentsExpanded;" in MENU
    assert "recentsTouched = true;" in MENU
    # More button hai, link nahi — page/drawer band nahi hota
    assert 'more.type = "button";' in MENU
    assert 'more.setAttribute("aria-expanded",' in MENU


def test_search_shows_all_matches_and_active_chat_visible():
    # search me More ke peeche kuch nahi chhupta
    assert "var showAll = !!q || recentsExpanded;" in MENU
    assert "if (!q && list.length > RECENTS_FIRST)" in MENU
    # khuli chat 6 ke baad ho toh highlight dikhne ke liye list khuli
    assert "if (i >= RECENTS_FIRST) recentsExpanded = true;" in MENU


def test_existing_recents_behaviour_kept():
    # khali chat Recents me nahi, click usi purani chat ko kholta hai
    assert "if (!(c.last_question || c.first_question)) return false;" in MENU
    assert 'a.href = "/?chat=" + c.id;' in MENU
    assert 'String(c.id) === String(current) ? " active" : ""' in MENU
    # heading chevron collapse + live refresh barkarar
    assert 'recents.classList.toggle("closed")' in MENU
    assert '"ganitra:chats-changed", loadRecents' in MENU
