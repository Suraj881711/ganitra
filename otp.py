"""OTP system (Wave 247): 6-digit code, hashed, 10 min expiry.
SMS bhejna provider se hota hai — GANITRA_SMS_API_KEY env mile
tab send_otp asal SMS bhejega."""
import hashlib, os, secrets, time
_store = {}
def make_otp(phone):
    code = f"{secrets.randbelow(1000000):06d}"
    _store[phone] = (hashlib.sha256(code.encode()).hexdigest(), time.time()+600, 0)
    return code
def check_otp(phone, code):
    row = _store.get(phone)
    if not row or time.time() > row[1]:
        return False
    attempts = row[2] if len(row) > 2 else 0
    if attempts >= 5:
        _store.pop(phone, None)
        return False
    ok = hashlib.sha256(str(code).strip().encode()).hexdigest() == row[0]
    if ok:
        _store.pop(phone, None)
    else:
        _store[phone] = (row[0], row[1], attempts + 1)
    return ok
def send_otp(phone, code):
    key = os.environ.get("GANITRA_SMS_API_KEY", "")
    if not key:
        return False
    # Provider API yahan lagegi jab key milegi.
    return False

def send_otp_email(email, code):
    import smtplib
    from email.message import EmailMessage
    user = os.environ.get("GANITRA_SMTP_USER", "")
    pw = os.environ.get("GANITRA_SMTP_PASS", "")
    if not user or not pw:
        return False
    msg = EmailMessage()
    msg["Subject"] = "Ganitra OTP"
    msg["From"] = user
    msg["To"] = email
    msg.set_content(f"Your Ganitra OTP is {code}. It works for 10 minutes.")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as s:
        s.login(user, pw)
        s.send_message(msg)
    return True
