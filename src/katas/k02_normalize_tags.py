def normalize_tags(tags: list[str]) -> list[str]:
    """Normalize a list of tags by removing duplicates and stripping whitespace and empty strings."""
    normalized = map(lambda tag: tag.strip().lower(), tags)
    return list(dict.fromkeys(filter(None, normalized)))
