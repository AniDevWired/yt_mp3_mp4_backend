from threading import Lock

_lock = Lock()
YOUTUBE_COOKIES = None

def set_cookies(cookie_string: str):
    global YOUTUBE_COOKIES
    with _lock:
        YOUTUBE_COOKIES = cookie_string

def get_cookies() -> str | None:
    with _lock:
        return YOUTUBE_COOKIES

def clear_cookies() -> None:
    global YOUTUBE_COOKIES
    with _lock:
        YOUTUBE_COOKIES = None