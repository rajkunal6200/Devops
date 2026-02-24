"""
Simple Flask application for DevOps Lab demo.
"""

from flask import Flask
import webbrowser
import threading
import os

app = Flask(__name__)


@app.route("/")
def home():
    """Return a welcome message for the DevOps Lab."""
    return "Welcome to DevOps Lab - Version 5"


def open_browser():
    try:
        webbrowser.open_new("http://127.0.0.1:5000")
    except Exception:
        # Browser launch can fail in headless/sandboxed environments.
        pass


if __name__ == "__main__":
    # Start browser in a separate thread unless disabled.
    if os.getenv("AUTO_OPEN_BROWSER", "1") == "1":
        threading.Timer(1.0, open_browser).start()
    app.run()
