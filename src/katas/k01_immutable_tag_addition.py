def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    """we keep the original tags list unchanged and return a new list with the added tag"""
    if tags is None:
        tags = []
    return tags + [tag]
