from katas.k01 import add_tag


def test_add_tag() -> None:
    assert add_tag("python") == ["python"]
    assert add_tag("java") == ["java"]
    assert add_tag("javascript") == ["javascript"]
