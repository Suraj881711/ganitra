"""Wave 368: account page upar wala hissa hata.

Suraj (12 Dec 2026): My Profile heading, Saved banner aur
Student Profile + details wali line account page par nahi —
seedha photo + profile fields + Save changes. Menu wala
Student Profile isse alag hai, woh nahi chhua.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACCOUNT = (ROOT / "templates" / "account.html").read_text(encoding="utf-8")
MENU = (ROOT / "templates" / "_menu.html").read_text(encoding="utf-8")


def test_top_heading_saved_banner_student_line_removed():
    assert 'id="profile-heading"' not in ACCOUNT
    assert "profile-saved" not in ACCOUNT
    assert "acct_saved_note" not in ACCOUNT
    assert "profile-person-label" not in ACCOUNT
    assert "profile-person-line" not in ACCOUNT
    assert ">Student Profile<" not in ACCOUNT


def test_photo_fields_save_still_present():
    # Photo click menu + remove andar hi, ek hi Save changes.
    assert 'id="profile-photo-btn"' in ACCOUNT
    assert 'id="profile-photo-choose"' in ACCOUNT
    assert 'id="profile-photo-remove"' in ACCOUNT
    assert 'action="/account/profile"' in ACCOUNT
    assert 'enctype="multipart/form-data"' in ACCOUNT
    assert "acct_save_btn" in ACCOUNT
    for field in ("profile-name", "profile-class", "profile-board",
                  "profile-dob", "profile-medium"):
        assert f'id="{field}"' in ACCOUNT


def test_menu_student_profile_untouched():
    assert "Student Profile" in MENU


def test_view_switch_js_no_heading_dependency():
    assert 'getElementById("profile-heading")' not in ACCOUNT
    assert 'id="settings-view"' in ACCOUNT
