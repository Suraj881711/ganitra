# PythonAnywhere deployment and 502 recovery

This repository now includes a WSGI callable at the project root: `wsgi.py`
exports `application`. The PythonAnywhere WSGI configuration must import that
callable. Do not use `from app import app`: `app.py` exposes an application
factory (`create_app()`) and only creates a local development server inside
its `__main__` block.

## PythonAnywhere web-app settings

Use the same Python minor version as CI: **Python 3.11**.

In the PythonAnywhere **Web** tab, set:

- **Source code**: the checked-out project directory, e.g.
  `/home/<your-username>/ganitra`.
- **Working directory**: that same project directory.
- **Virtualenv**: the virtualenv created for Python 3.11, e.g.
  `/home/<your-username>/.virtualenvs/ganitra311`.
- **WSGI configuration file**: edit the file linked by the Web tab; it is
  outside this repository and is not automatically replaced by a Git pull.

Create the virtualenv and install the repository's exact runtime/test
requirements (the current requirements file also contains pytest):

```bash
mkvirtualenv --python=/usr/bin/python3.11 ganitra311
workon ganitra311
cd /home/<your-username>/ganitra
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If the virtualenv already exists, activate it instead of recreating it.

## WSGI configuration

Replace the default PythonAnywhere WSGI script's application import with the
following pattern. Substitute only your own home/project paths; do not commit
this host-specific file or secret values to the repository.

```python
import os
import sys
from pathlib import Path

PROJECT_HOME = "/home/<your-username>/ganitra"
if PROJECT_HOME not in sys.path:
    sys.path.insert(0, PROJECT_HOME)

# Matplotlib must have a writable config/cache directory on this host.
MPL_DIR = Path("/home/<your-username>/.cache/ganitra-matplotlib")
MPL_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPL_DIR))

# Optional: set GANITRA_DB_PATH to the existing, backed-up SQLite database
# location if it is not already configured. Ensure its parent directory exists.
# Do not change this path casually: changing it makes the app open a different DB.

from wsgi import application
```

The WSGI import creates the Flask application using `create_app()`; startup
also attempts the lightweight SQLite warm-up. The app deliberately logs a
warm-up failure and continues, so a successful WSGI import alone does not prove
that account/chat persistence is healthy.

## Environment variables (names only)

Set secrets in the PythonAnywhere WSGI environment before importing
`application`; never put secret values in Git, issue comments, screenshots,
or logs.

Core production settings:

- `GANITRA_SECRET_KEY` — stable, long random session-signing secret. Without
  it, the app generates a per-process key and users' sessions are invalidated
  on reload.
- `GANITRA_SECURE_COOKIES` — set to `1` for HTTPS production cookies.
- `GANITRA_DB_PATH` — optional absolute path to the persistent SQLite DB.
  Back up the existing DB before moving or changing this path.
- External AI provider keys are not required and must not be configured:
  Gemini, Groq, OpenRouter, OpenAI-compatible endpoints, Gemini Vision, and
  provider-backed streaming are hard-disabled in application code. Remove
  legacy provider-key variables from the PythonAnywhere WSGI environment;
  setting them cannot enable provider calls.
- `GANITRA_CSRF_PROTECT` — production CSRF-protection switch; review the
  current security module and exercise all state-changing forms before
  enabling it.
- `GANITRA_AI_STREAM` — external AI streaming is disabled; this
  setting is ignored by the API-free runtime.

Other optional integrations/features read environment settings including
`GANITRA_SMS_API_KEY`, `GANITRA_SMTP_USER`, `GANITRA_SMTP_PASS`,
`GANITRA_TESSERACT_CMD`, `GANITRA_AUTH_IP_LIMIT`, `GANITRA_AUTH_IP_WINDOW`,
`GANITRA_SOLVE_RATE_LIMIT`, `GANITRA_NFLOG`, `GANITRA_LIVEBANK`,
`GANITRA_AIVERIFY`, `GANITRA_DEEP_SOLVE`, and
`GANITRA_DEEP_SOLVE_LOG`. Do not enable optional integrations without
configuring and testing their dependencies.

## Reload and diagnose a 502

After changing code, dependencies, paths, or WSGI settings, use the **Reload**
button in the PythonAnywhere Web tab. A Git pull alone does not reload running
WSGI workers.

For a 502/backend error, open the Web tab's **Error log** immediately after a
failed request. The traceback is the authoritative diagnosis. Check, in order:

1. WSGI import target and callable: it should resolve to
   `wsgi.application`, not a nonexistent `app.app`.
2. Source-code path and working directory: both must point at the checkout
   containing `app.py`, `wsgi.py`, and `requirements.txt`.
3. Virtualenv and Python version: the Web tab's virtualenv must contain the
   dependencies installed from this repository's `requirements.txt`.
4. Import-time exceptions: missing packages, Python-version incompatibility,
   syntax errors, or a local module shadowing a standard/library package.
5. Writable paths: the DB parent directory and `MPLCONFIGDIR` must be
   writable by the web-app user.
6. Resource/startup limits: inspect the traceback and worker logs before
   attributing a failure to CPU or memory.

Do not paste API keys, session secrets, database contents, or student data into
diagnostic reports. Share only the traceback with secret values redacted.

## Post-test deploy smoke check

Only after the branch's full regression suite passes and a deployment is
explicitly approved:

1. Back up the current SQLite database using the repository's backup script
   and verify the backup exists before any path migration.
2. Deploy the tested commit to PythonAnywhere, install any changed requirements,
   verify Web-tab paths/virtualenv/WSGI import, and reload.
3. Confirm the homepage returns HTTP 200 and the browser loads its static assets.
4. Check sign-in using a dedicated test account; do not alter real student data.
5. Exercise a known maths question through the UI and `/api/solve`, then a
   general/non-maths prompt through the general-assistant flow.
6. Exercise a test group with a question/reply and verify ordinary posts and
   reactions do not trigger unsolicited Ganitra responses.
7. Check the PythonAnywhere error log after each flow and confirm no new
   traceback. Verify DB persistence across a WSGI reload.
8. Do not call the deployment healthy until these checks pass. Do not expose
   environment-variable values in the report.
