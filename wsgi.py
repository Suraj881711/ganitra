"""PythonAnywhere / WSGI entry point for Ganitra.

Configure the PythonAnywhere WSGI file to add this project directory to
sys.path, then import application from this module.
"""
from app import create_app

application = create_app()
