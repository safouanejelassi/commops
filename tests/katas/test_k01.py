from katas.k01 import add_tag


def test_add_tag() -> None:
    assert add_tag("python") == ["python"]
    assert add_tag("java") == ["java"]
    assert add_tag("javascript") == ["javascript"]

def test_add_tag_with_existing_tags() -> None:
    existing_tags = ["python", "java"]
    assert add_tag("javascript", existing_tags) == ["python", "java", "javascript"]
