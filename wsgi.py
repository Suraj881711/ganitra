"""PythonAnywhere / WSGI entry point for Ganitra.

The PythonAnywhere WSGI file may import ``application`` directly from
this module. Resolve the project directory here as well, so startup
does not depend on a separately configured sys.path entry.
"""
import os
import sys
import tempfile
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
project_text = str(PROJECT_DIR)
if project_text not in sys.path:
    sys.path.insert(0, project_text)

# Matplotlib may be imported by optional answer/plotting paths. On
# PythonAnywhere the account home cache is not always writable; use a
# writable temporary directory unless the operator supplied one.
mpl_dir = os.environ.setdefault(
    "MPLCONFIGDIR",
    str(Path(tempfile.gettempdir()) / "ganitra-mplconfig"))
Path(mpl_dir).mkdir(parents=True, exist_ok=True)

from app import create_app

application = create_app()
