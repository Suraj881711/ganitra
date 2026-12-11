"""Temporary migration adapter for pre-Wave-246 test sign-up fixtures.

Older regression files submit the retired name/class/board/favourites form.
The production app intentionally accepts only the current name/username/email/
password/confirm contract. This adapter upgrades those *test-only* requests
before they reach Flask; it is never imported by the application.
New auth tests should submit the current contract directly.
"""
import re

from flask.testing import FlaskClient


_original_post = FlaskClient.post
_legacy_signup_sequence = 0


def _current_contract_post(self, *args, **kwargs):
    global _legacy_signup_sequence
    path = args[0] if args else kwargs.get("path", "")
    data = kwargs.get("data")
    if path == "/signup" and isinstance(data, dict):
        payload = dict(data)
        required = ("name", "username", "email", "password", "confirm")
        legacy_fields = {"class", "board", "goal", "hobby", "favourite"}
        # Only upgrade a recognisable retired fixture. Never turn an
        # intentionally incomplete current signup into a valid one.
        is_legacy = bool(legacy_fields.intersection(payload))
        if is_legacy and not all(
                str(payload.get(key, "")).strip() for key in required):
            name = str(payload.get("name", "Legacy Test Student")).strip()
            password = str(payload.get("password", "legacy-test-password"))
            if name and password:
                _legacy_signup_sequence += 1
                slug = re.sub(r"[^a-z0-9]+", ".", name.lower()).strip(".") or "student"
                # Keep the legacy display name as the login username so
                # existing sign-in assertions continue to exercise the
                # current account lookup, not a retired favourite-answer flow.
                payload.update({
                    "username": name,
                    "email": f"{slug}.{_legacy_signup_sequence}@example.test",
                    "confirm": password,
                })
                kwargs["data"] = payload
    return _original_post(self, *args, **kwargs)


FlaskClient.post = _current_contract_post
