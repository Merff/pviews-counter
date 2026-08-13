def views_key(kind: str, item_id: str) -> str:
    return f"{kind}_views_count:{item_id}"


def updates_key(kind: str) -> str:
    return f"{kind}_views_count:updates"
