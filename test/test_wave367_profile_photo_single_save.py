"""Wave 367: profile photo ek hi Save changes se.

Suraj (12 Dec 2026): photo par click karo to photos/gallery
open ho, remove bhi usi ke andar ho; alag Choose File /
Upload photo / Remove photo button nahi. Ek hi Save changes
se puri profile done — photo change/remove + baaki details
sab ek saath. Select/remove par sirf preview, asal save
Save changes par hi.
"""
import base64
import io
import os

import pytest

CLEAN_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8"
    "z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")

# Current signup fields (name/username/email/password/confirm);
# purana goal/hobby/favourite payload ab 200 deta hai, 302 nahi.
SIGNUP = {"name": "W367 Tester", "username": "w367tester",
          "email": "w367@test.example", "class": "8", "board": "CBSE",
          "password": "w367-pass", "confirm": "w367-pass"}

PROFILE = {"name": "W367 Tester", "class": "9", "board": "CBSE",
           "dob": "2010-06-06", "medium": "Hindi"}


@pytest.fixture()
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "t.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    application = create_app()
    application.config["TESTING"] = True
    return application


@pytest.fixture()
def client(app):
    return app.test_client()


def _signup(client):
    r = client.post("/signup", data=dict(SIGNUP))
    assert r.status_code == 302


def _save(client, **over):
    data = {**PROFILE, **over}
    return client.post("/account/profile", data=data,
                       content_type="multipart/form-data")


def test_photo_and_details_save_together(client):
    _signup(client)
    r = _save(client, photo=(io.BytesIO(CLEAN_PNG), "me.png"))
    assert r.status_code == 302
    # Photo bhi save, details bhi — ek hi Save changes se.
    r = client.get("/account/photo/file")
    assert r.status_code == 200 and r.data == CLEAN_PNG
    page = client.get("/account").get_data(as_text=True)
    assert 'value="9"' in page  # class 8 -> 9 bhi save hua


def test_remove_photo_with_same_save(client):
    _signup(client)
    _save(client, photo=(io.BytesIO(CLEAN_PNG), "me.png"))
    assert client.get("/account/photo/file").status_code == 200
    r = _save(client, **{"class": "10", "remove_photo": "1"})
    assert r.status_code == 302
    assert client.get("/account/photo/file").status_code == 404
    page = client.get("/account").get_data(as_text=True)
    assert 'value="10"' in page


def test_no_photo_change_keeps_existing_photo(client):
    _signup(client)
    _save(client, photo=(io.BytesIO(CLEAN_PNG), "me.png"))
    # Sirf details badlo, photo field khaali — photo waisi rahe.
    r = _save(client, **{"class": "11"})
    assert r.status_code == 302
    r = client.get("/account/photo/file")
    assert r.status_code == 200 and r.data == CLEAN_PNG


def test_bad_photo_saves_nothing(client):
    _signup(client)
    r = _save(client, photo=(io.BytesIO(b"not an image"), "x.png"))
    assert r.status_code == 200  # error page, redirect nahi
    assert client.get("/account/photo/file").status_code == 404
    page = client.get("/account").get_data(as_text=True)
    assert 'value="9"' not in page  # details bhi save nahi hui


def test_ui_photo_click_menu_no_separate_buttons():
    root = os.path.join(os.path.dirname(__file__), "..")
    html = open(os.path.join(root, "templates", "account.html"),
                encoding="utf-8").read()
    # Photo khud clickable, menu usi ke andar: choose + remove.
    assert 'id="profile-photo-btn"' in html
    assert 'id="profile-photo-menu"' in html
    assert 'id="profile-photo-choose"' in html
    assert 'id="profile-photo-remove"' in html
    assert "input.click()" in html  # gallery open
    assert "URL.createObjectURL" in html  # select par preview
    assert 'name="remove_photo"' in html
    # Alag upload/remove form ya button UI me nahi.
    assert 'action="/account/photo"' not in html
    assert 'action="/account/photo/delete"' not in html
    assert "acct_upload_photo" not in html
    # Ek hi profile form, photo usi ke andar (multipart).
    assert html.count('action="/account/profile"') == 1
    assert 'enctype="multipart/form-data"' in html
    form_at = html.index('action="/account/profile"')
    assert form_at < html.index('id="profile-photo-btn"')
    assert html.index('id="profile-photo-input"') < \
        html.index("acct_save_btn")
