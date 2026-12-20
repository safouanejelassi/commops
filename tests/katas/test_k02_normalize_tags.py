from katas.k02_normalize_tags import normalize_tags


def test_normalize_tags_works_on_empty_list() -> None:
    assert normalize_tags([]) == []


def test_normalize_tags_removes_duplicates_values() -> None:
    assert normalize_tags(["python ", "java", "javascript", "python"]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_removes_duplicates_after_stripping_whitespace() -> None:
    assert normalize_tags([" python ", "java", "javascript", "python"]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_removes_duplicates_after_lowercasing() -> None:
    assert normalize_tags(["Python", "java", "javascript", "python"]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_removes_empty_strings() -> None:
    assert normalize_tags(["python", "", "java", "javascript", "  "]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_removes_whitespace() -> None:
    assert normalize_tags([" python ", " java ", " javascript "]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_lowercase_tags() -> None:
    assert normalize_tags(["PYTHON", "JAVA", "JAVASCRIPT"]) == [
        "python",
        "java",
        "javascript",
    ]


def test_normalize_tags_keeps_original_list_unchanged() -> None:
    original = [" python ", " java ", " javascript ", " python ", ""]
    result = normalize_tags(original)
    assert result == ["python", "java", "javascript"]
    assert original == [" python ", " java ", " javascript ", " python ", ""]
