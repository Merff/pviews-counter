import re

_ID_RE = re.compile(r"[0-9]+")
_PERMALINK_RE = re.compile(r"[a-zA-Z0-9]+")


def extract_id(value: str) -> str | None:
    match = _ID_RE.search(value)
    return match.group(0) if match else None


def extract_permalink(value: str) -> str | None:
    match = _PERMALINK_RE.search(value)
    return match.group(0) if match else None
