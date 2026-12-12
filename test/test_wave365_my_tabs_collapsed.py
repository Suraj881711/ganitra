"""Wave 365: My Tabs list default band, click par khule (Suraj, 12 Dec 2026).

"ye tab nhi dikhana chahiye jab us par click kare jabhi open
hona chahiye" — jad: .menu-recents-list{display:block} ne
[hidden] ko override kar diya tha, list hamesha dikhti thi.
New Tab hamesha dikhe, menu design/order/icons, Recents More
barkarar.
"""
from pathlib import Path

MENU = (Path(__file__).resolve().parent.parent
        / "templates" / "_menu.html").read_text(encoding="utf-8")


def test_tabs_list_hidden_by_default():
    assert 'id="menu-tabs-list" hidden' in MENU
    # display:block [hidden] ko override na kare
    assert ".left-sidebar #menu-tabs-list[hidden]{display:none!important}" in MENU
    assert 'id="menu-my-tabs" aria-expanded="false"' in MENU
    assert 'aria-controls="menu-tabs-list"' in MENU


def test_click_toggles_tabs_list():
    assert "box.hidden = !box.hidden;" in MENU
    assert 'a.setAttribute("aria-expanded",' in MENU
    assert 'box.hidden ? "false" : "true"' in MENU
    # click page nahi badalta, drawer band nahi hota
    assert 'if (a.id === "menu-my-tabs")' in MENU


def test_new_tab_always_visible_and_order_kept():
    tabs = MENU.index('id="menu-my-tabs"')
    lst = MENU.index('id="menu-tabs-list"')
    new_tab = MENU.index('id="menu-new-chat"')
    assert tabs < lst < new_tab
    assert ">New Tab</a>" in MENU
    # New Tab list ke andar nahi, alag menu row hai
    assert 'class="menu-new-chat" id="menu-new-chat"' in MENU


def test_recents_more_kept():
    assert "var RECENTS_FIRST = 6;" in MENU
    assert 'recentsExpanded ? "Show less" : "More"' in MENU
