"""PythonAnywhere WSGI entry-point smoke tests.

Run the import in a fresh interpreter so module caches and the test
runner's working directory cannot hide a broken deployment import.
"""
import os
import subprocess
import sys


def test_wsgi_exports_callable_application_in_clean_process(tmp_path):
    env = os.environ.copy()
    env["GANITRA_DB_PATH"] = str(tmp_path / "ganitra-users.sqlite3")
    env["MPLCONFIGDIR"] = str(tmp_path / "mplconfig")
    env["GANITRA_NFLOG"] = "0"

    script = (
        "import wsgi; "
        "assert callable(wsgi.application); "
        "assert wsgi.application.name == 'app'; "
        "assert wsgi.application.test_client().get('/').status_code "
        "in (200, 302, 401, 403)"
    )
    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=os.path.dirname(os.path.dirname(__file__)),
        env=env,
        capture_output=True,
        text=True,
        timeout=45,
    )
    assert result.returncode == 0, (
        "Fresh-process WSGI import failed:\n"
        f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )
