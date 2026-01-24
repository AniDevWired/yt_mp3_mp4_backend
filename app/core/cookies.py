import os
from threading import Lock

_lock = Lock()
COOKIE_FILE = "cookies.txt"

def set_cookies(cookie_string: str):
    with _lock:
        with open(COOKIE_FILE, "w") as f:
            f.write(cookie_string)


def get_cookies() -> str | None:
    if not os.path.isfile(COOKIE_FILE):
        return None
    with _lock:
        with open(COOKIE_FILE, "r") as f:
            return f.read()

def clear_cookies() -> None:
    with _lock:
        if os.path.isfile(COOKIE_FILE):
            os.remove(COOKIE_FILE)