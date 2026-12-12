"""Wave 370: Save changes karte hi direct chat page.

Suraj (12 Dec 2026): profile Save changes kar dete hai toh
chat page par open hona chahiye direct. Error par wahi
profile page par error dikhe. Photo+details ek save barkarar.
"""
import base64
import io

import pytest

CLEAN_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8"
    "z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")

# Current signup fields (name/username/email/password/confirm);
# purana goal/hobby/favourite payload ab 200 deta hai, 302 nahi.
SIGNUP = {"name": "W370 Tester", "username": "w370tester",
          "email": "w370@test.example", "class": "8", "board": "CBSE",
          "password": "w370-pass", "confirm": "w370-pass"}

PROFILE = {"name": "W370 Tester", "class": "9", "board": "CBSE",
           "dob": "2010-06-06", "medium": "Hindi"}


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "t.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    application = create_app()
    application.config["TESTING"] = True
    return application.test_client()


def _signup(client):
    assert client.post("/signup", data=dict(SIGNUP)).status_code == 302


def test_save_changes_opens_chat_page_direct(client):
    _signup(client)
    r = client.post("/account/profile", data=dict(PROFILE),
                    content_type="multipart/form-data")
    assert r.status_code == 302
    # Direct chat page ("/"), profile par wapas nahi.
    assert r.headers["Location"].endswith("/")
    assert "/account" not in r.headers["Location"]


def test_save_with_photo_also_opens_chat_and_saves_both(client):
    _signup(client)
    r = client.post(
        "/account/profile",
        data={**PROFILE, "photo": (io.BytesIO(CLEAN_PNG), "me.png")},
        content_type="multipart/form-data")
    assert r.status_code == 302
    assert r.headers["Location"].endswith("/")
    # Photo + details ek hi save me barkarar.
    photo = client.get("/account/photo/file")
    assert photo.status_code == 200 and photo.data == CLEAN_PNG
    page = client.get("/account").get_data(as_text=True)
    assert 'value="9"' in page


def test_error_stays_on_profile_with_error(client):
    _signup(client)
    # Class khaali — error, chat page par nahi jana chahiye.
    r = client.post("/account/profile",
                    data={**PROFILE, "class": ""},
                    content_type="multipart/form-data")
    assert r.status_code == 200
    # Galat photo par bhi wahi profile, kuch save nahi.
    r = client.post(
        "/account/profile",
        data={**PROFILE, "photo": (io.BytesIO(b"not an image"), "x.png")},
        content_type="multipart/form-data")
    assert r.status_code == 200
    assert client.get("/account/photo/file").status_code == 404
