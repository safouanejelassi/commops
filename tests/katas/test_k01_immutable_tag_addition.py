from katas.k01_immutable_tag_addition import add_tag


def test_add_tags_add_a_tag() -> None:
    assert add_tag("python") == ["python"]


def test_if_add_tags_do_not_share_data() -> None:
    assert add_tag("python") == ["python"]
    assert add_tag("java") == ["java"]


def test_add_tags_when_we_pass_existing_tags() -> None:
    existing_tags = ["python", "java"]
    assert add_tag("javascript", existing_tags) == ["python", "java", "javascript"]


def test_is_add_tags_immutable() -> None:
    existing_tags = ["python", "java"]
    new_tags = add_tag("javascript", existing_tags)
    assert new_tags == ["python", "java", "javascript"]
    assert existing_tags == [
        "python",
        "java",
    ]  # Ensure the original list is not modified
