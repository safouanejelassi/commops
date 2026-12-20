from katas.k01_immutable_tag_addition import add_tag


def test_add_tag_works_correctly() -> None:
    assert add_tag("python") == ["python"]


def test_is_add_tag_share_data() -> None:
    assert add_tag("python") == ["python"]
    assert add_tag("java") == ["java"]


def test_add_tag_with_existing_tags() -> None:
    existing_tags = ["python", "java"]
    assert add_tag("javascript", existing_tags) == ["python", "java", "javascript"]


def test_is_tags_immutable() -> None:
    existing_tags = ["python", "java"]
    new_tags = add_tag("javascript", existing_tags)
    assert new_tags == ["python", "java", "javascript"]
    assert existing_tags == [
        "python",
        "java",
    ]  # Ensure the original list is not modified
