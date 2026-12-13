"""Wave 110 regression: the current centralized menu owns Settings.

The V2 menu moved the row into templates/_menu.html, changed the
destination to /settings, and uses its current inline SVG gear.
These checks pin that single source of truth rather than stale
copies in page templates.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
MENU = (TEMPLATES / "_menu.html").read_text(encoding="utf-8")

OLD_CIRCLE = '<circle cx="12" cy="12" r="3.2"/>'
OLD_SPOKES = "M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3"


def test_old_spoke_gear_gone_from_all_templates():
    for path in TEMPLATES.glob("*.html"):
        text = path.read_text(encoding="utf-8")
        assert OLD_CIRCLE not in text, path.name
        assert OLD_SPOKES not in text, path.name


def test_central_menu_has_one_current_settings_gear():
    assert MENU.count('<a href="/settings">') == 1
    start = MENU.index('<a href="/settings">')
    row = MENU[start:MENU.index('</a>', start)]
    assert 'viewBox="0 0 24 24"' in row
    assert 'stroke="currentColor"' in row
    assert 'path d="M12.22 2h-.44' in row
    assert 'Settings' in row


def test_settings_destination_is_not_the_profile_route():
    assert '<a href="/settings">' in MENU
    assert '<a href="/account">' in MENU
    assert 'href="/account">Settings' not in MENU
