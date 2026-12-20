def normalize_tags(tags: list[str]) -> list[str]:
    """Normalize a list of tags by removing duplicates and stripping whitespace and empty strings.
    lowercase all tags, and the order of tags is preserved."""
    return list(
        dict.fromkeys(
            stripped_lowered_tag
            for tag in tags
            if (stripped_lowered_tag := tag.strip().lower())
        )
    )
