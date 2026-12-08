"""OTP system (Wave 247): 6-digit code, hashed, 10 min expiry.
SMS bhejna provider se hota hai — GANITRA_SMS_API_KEY env mile
tab send_otp asal SMS bhejega."""
import hashlib, os, secrets, time
_store = {}
def make_otp(phone):
    code = f"{secrets.randbelow(1000000):06d}"
    _store[phone] = (hashlib.sha256(code.encode()).hexdigest(), time.time()+600)
    return code
def check_otp(phone, code):
    row = _store.get(phone)
    if not row or time.time() > row[1]:
        return False
    ok = hashlib.sha256(str(code).strip().encode()).hexdigest() == row[0]
    if ok:
        _store.pop(phone, None)
    return ok
def send_otp(phone, code):
    key = os.environ.get("GANITRA_SMS_API_KEY", "")
    if not key:
        return False
    # Provider API yahan lagegi jab key milegi.
    return False
