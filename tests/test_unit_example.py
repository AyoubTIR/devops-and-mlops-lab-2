from app import delete_at_index


def test_delete_at_valid_index():
    items = ["a", "b", "c"]
    result = delete_at_index(items, 1)
    assert result == ["a", "c"]


def test_delete_at_invalid_index():
    items = ["a", "b", "c"]
    result = delete_at_index(items, 10)
    assert result == ["a", "b", "c"]


def test_delete_at_first_index():
    items = ["a", "b", "c"]
    result = delete_at_index(items, 0)
    assert result == ["b", "c"]