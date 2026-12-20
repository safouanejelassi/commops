from katas.k02_normalize_tags import normalize_tags


def test_normalize_tags_empty_list() -> None:
    assert normalize_tags([]) == []


def test_normalize_tags_duplicates() -> None:
    assert normalize_tags([" python ", " java ", " javascript ", " python ", ""]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_case_insensitive() -> None:
    assert normalize_tags([" Python ", " JAVA ", " JavaScript ", " python ", ""]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_whitespace() -> None:
    assert normalize_tags(
        ["   ", "  java  ", "   javascript   ", "   python   ", "   "]
    ) == ["java", "javascript", "python"]


def test_normalize_tags_immutable() -> None:
    original = [" python ", " java ", " javascript ", " python ", ""]
    result = normalize_tags(original)
    assert result == ["python", "java", "javascript"]
    assert original == [" python ", " java ", " javascript ", " python ", ""]
