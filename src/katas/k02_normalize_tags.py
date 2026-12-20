def normalize_tags(tags: list[str]) -> list[str]:
    """Normalize a list of tags by removing duplicates and stripping whitespace and empty strings.
    lowercase all tags, and the order of tags is preserved."""
    return list(dict.fromkeys(tag.strip().lower() for tag in tags if tag.strip()))
