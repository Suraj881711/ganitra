"""Real Chromium end-to-end coverage for Group Study + shared keyboard.

These tests use an isolated SQLite database and a real local HTTP server.
They exercise browser DOM initialization, tab navigation, English/Maths
symbol insertion, and the 4-second live-message polling path.
"""
import json
import threading

import pytest
from werkzeug.serving import make_server

import groups as study_groups


@pytest.fixture()
def browser_group(tmp_path, monkeypatch):
    pytest.importorskip("playwright.sync_api")
    from playwright.sync_api import sync_playwright

    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "browser-e2e.db"))
    monkeypatch.setenv("MPLCONFIGDIR", str(tmp_path / "mplconfig"))
    monkeypatch.delenv("GANITRA_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_GROQ_API_KEY", raising=False)
    monkeypatch.delenv("GANITRA_OPENROUTER_API_KEY", raising=False)

    from app import create_app
    app = create_app()
    app.config["TESTING"] = True

    def signup(name, phone):
        client = app.test_client()
        slug = name.lower().replace(" ", ".")
        response = client.post("/signup", data={
            "name": name, "username": slug,
            "email": slug + "@example.test",
            "password": "browser-e2e-password",
            "confirm": "browser-e2e-password",
        })
        assert response.status_code == 302
        with client.session_transaction() as session:
            uid = session["user_id"]
        client.post("/groups/phone", data={"phone": phone})
        return client, uid

    owner, owner_id = signup("Browser Owner", "9810000101")
    member, member_id = signup("Browser Member", "9810000102")
    group, failures, error = study_groups.create_group(
        owner_id, "Browser E2E Maths", ["9810000102"])
    assert error is None and not failures

    server = make_server("127.0.0.1", 0, app, threaded=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{server.server_port}"
    cookie = member.get_cookie("session")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        context.add_cookies([{
            "name": "session", "value": cookie.value,
            "url": base_url,
        }])
        page = context.new_page()
        try:
            yield page, base_url, group["id"], member_id
        finally:
            browser.close()
            server.shutdown()
            thread.join(timeout=5)


def test_group_tabs_keyboard_and_live_refresh_in_chromium(browser_group):
    page, base_url, group_id, member_id = browser_group
    page.goto(f"{base_url}/groups/{group_id}", wait_until="networkidle")
    composer = page.locator("#gs-msg")
    keyboard = page.locator('[data-ganitra-keyboard][data-gk-target="#gs-msg"]')
    assert composer.is_visible() and keyboard.count() == 1

    # Tabs must work even though their inline scripts are authored in head_extra.
    for name in ("assignments", "resources", "polls", "tasks", "chat"):
        page.locator(f'[data-gs-tab="{name}"]').click()
        assert page.locator(f"#gs-{name}").is_visible()

    # Maths symbols insert at the active cursor in the Group composer.
    keyboard.get_by_role("button", name="∑ Maths").click()
    keyboard.get_by_role("button", name="3. Calculus").click()
    keyboard.get_by_role("button", name="Calculus", exact=True).click()
    keyboard.get_by_role("button", name="∫", exact=True).click()
    assert "∫" in composer.input_value()

    # Insertion respects a selected cursor range rather than appending blindly.
    composer.fill("ab")
    composer.evaluate("(el) => el.setSelectionRange(1, 1)")
    keyboard.get_by_role("button", name="∫", exact=True).click()
    assert composer.input_value() == "a∫b"

    # Configurable matrix editor builds a visual grid and inserts editable LaTeX.
    composer.fill("")
    keyboard.get_by_role("button", name="Matrix Builder").click()
    keyboard.locator(".gk-panel:visible").get_by_label("Matrix rows").select_option("2")
    keyboard.locator(".gk-panel:visible").get_by_label("Matrix columns").select_option("3")
    matrix_cells = keyboard.locator(".gk-panel:visible .gk-matrix-cell")
    for index, value in enumerate(("1", "2", "3", "4", "5", "6")):
        matrix_cells.nth(index).fill(value)
    keyboard.get_by_role("button", name="Insert matrix").click()
    assert composer.input_value() == r"\begin{bmatrix}1 & 2 & 3\\4 & 5 & 6\end{bmatrix}"

    # English QWERTY mode shares the same composer.
    composer.fill("")
    keyboard.get_by_role("button", name="ABC English").click()
    keyboard.get_by_role("button", name="Type q", exact=True).click()
    assert composer.input_value() == "q"

    # Handwriting recognition returns editable text; it must never auto-submit.
    page.route("**/photo-vision", lambda route: route.fulfill(
        status=200, content_type="application/json",
        body=json.dumps({"kind": "text", "text": "2x + 3 = 7",
                         "prefill": "2x + 3 = 7", "backend": "test"})))
    keyboard.get_by_role("button", name="✍ Write").click()
    canvas = keyboard.locator(".gk-handwriting-canvas")
    assert canvas.is_visible()
    canvas_box = canvas.bounding_box()
    assert canvas_box is not None
    page.mouse.move(canvas_box["x"] + 30, canvas_box["y"] + 45)
    page.mouse.down()
    page.mouse.move(canvas_box["x"] + 100, canvas_box["y"] + 65, steps=5)
    page.mouse.up()
    keyboard.get_by_role("button", name="Recognize").click()
    keyboard.locator(".gk-handwriting-panel").wait_for(state="hidden")
    assert "2x + 3 = 7" in composer.input_value()

    # Mobile viewport: keyboard panel becomes a bottom sheet within the screen.
    page.set_viewport_size({"width": 390, "height": 844})
    page.get_by_role("button", name="∑ Maths").click()
    panel = page.locator(".gk-panel:visible").first
    assert panel.is_visible()
    box = panel.bounding_box()
    assert box is not None and abs(box["x"]) <= 1
    assert box["y"] + box["height"] >= 840

    # Close the bottom sheet before using the composer on the narrow viewport.
    page.keyboard.press("Escape")

    # A message created after page load must appear via the 4-second poll.
    composer.fill("Browser live update check")
    # Wait for the browser's navigation response: evaluate() returns
    # before the form POST necessarily reaches the server.
    # The native form submission navigates back to the group page.
    # Wait for that navigation itself (not only the POST response), so
    # the next polling assertion cannot race a still-running navigation.
    with page.expect_navigation(
            url=f"**/groups/{group_id}/post",
            wait_until="networkidle", timeout=8000):
        composer.evaluate("(el) => el.form.requestSubmit()")
    assert any(p["body"] == "Browser live update check"
               for p in study_groups.list_posts(group_id))

    # The POST route redirects/renders the group page; return to its
    # canonical URL only after the form navigation has completed.
    if page.url.endswith(f"/groups/{group_id}/post"):
        page.goto(f"{base_url}/groups/{group_id}", wait_until="networkidle")

    # Verify a message written by another session appears through
    # the four-second polling endpoint.
    study_groups.post_message(group_id, member_id, "Server-side polling check")
    page.get_by_text("Server-side polling check").wait_for(timeout=8000)



def test_menu_group_entry_and_keyboard_on_non_group_pages(browser_group):
    page, base_url, _group_id, _member_id = browser_group
    page.goto(f"{base_url}/", wait_until="networkidle")

    # The same keyboard is mounted on the main chat composer, not
    # just Group. Verify the homepage target before opening the menu.
    home_composer = page.locator("#q")
    home_keyboard = page.locator(
        '[data-ganitra-keyboard][data-gk-target="#q"]')
    assert home_composer.is_visible() and home_keyboard.count() == 1
    home_keyboard.get_by_role("button", name="∑ Maths").click()
    home_keyboard.get_by_role("button", name="3. Calculus").click()
    home_keyboard.get_by_role("button", name="Calculus", exact=True).click()
    home_keyboard.get_by_role("button", name="∫", exact=True).click()
    assert "∫" in home_composer.input_value()

    # Group Study is reached from Ganitra's existing hamburger menu.
    page.locator("details.nav-menu > summary").click()
    assert page.locator('.nav-dropdown a[href="/groups"]').count() == 1
    assert page.locator('.nav-dropdown a[href="/groups?type=personal"]').count() == 1
    assert page.locator('.nav-dropdown a[href="/groups?type=ganitra"]').count() == 1
    page.locator('.nav-dropdown a[href="/groups?type=personal"]').click()
    assert page.url.endswith("/groups?type=personal")
    assert page.get_by_role("heading", name="Group Create").is_visible()

    # The shared keyboard must be available beyond the homepage and Group.
    page.goto(f"{base_url}/practice", wait_until="networkidle")
    page.locator("form[action='/practice/start'] button").click()
    answer = page.locator(".practice-q input[type='text']").first
    answer.wait_for(state="visible")
    keyboard = answer.locator("xpath=following-sibling::div[@data-ganitra-keyboard]")
    assert keyboard.count() == 1
    keyboard.locator(".gk-toolbar button", has_text="∑ Maths").click()
    page.get_by_role("button", name="3. Calculus").click()
    page.get_by_role("button", name="Calculus", exact=True).click()
    page.get_by_role("button", name="∫", exact=True).click()
    assert "∫" in answer.input_value()



def test_group_keyboard_mobile_layout_has_no_horizontal_overflow(browser_group):
    page, base_url, group_id, _member_id = browser_group
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(f"{base_url}/groups/{group_id}", wait_until="networkidle")
    composer = page.locator("#gs-msg")
    keyboard = page.locator(".gs-composer [data-ganitra-keyboard]")
    assert composer.is_visible() and keyboard.count() == 1
    keyboard.get_by_role("button", name="∑ Maths").click()
    panel = keyboard.locator(".gk-panel")
    assert panel.is_visible()
    assert panel.evaluate("(el) => el.getBoundingClientRect().width <= window.innerWidth")
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    keyboard.get_by_role("button", name="Matrix Builder").click()
    assert keyboard.locator(".gk-panel:visible .gk-matrix-cell").count() >= 4
