from list_utils import remove_duplicates

import pytest


def test_remove_duplicates_basic():
    assert remove_duplicates([1, 2, 3, 2, 1]) == [1, 2, 3]


def test_remove_duplicates_strings():
    assert remove_duplicates(["a", "b", "a", "c"]) == ["a", "b", "c"]


def test_remove_duplicates_preserves_order():
    assert remove_duplicates([3, 1, 2, 1, 3]) == [3, 1, 2]


def test_remove_duplicates_no_duplicates():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_remove_duplicates_all_same():
    assert remove_duplicates([5, 5, 5, 5]) == [5]


def test_remove_duplicates_mixed_types():
    assert remove_duplicates([1, "a", 1, "a", 2]) == [1, "a", 2]


def test_remove_duplicates_single_element():
    assert remove_duplicates([42]) == [42]


def test_remove_duplicates_floats():
    assert remove_duplicates([1.1, 2.2, 1.1, 3.3]) == [1.1, 2.2, 3.3]


def test_remove_duplicates_booleans():
    assert remove_duplicates([True, False, True, False]) == [True, False]


def test_remove_duplicates_tuples():
    assert remove_duplicates([(1, 2), (3, 4), (1, 2)]) == [(1, 2), (3, 4)]


def test_remove_duplicates_empty_list():
    assert remove_duplicates([]) == []


def test_remove_duplicates_zero():
    assert remove_duplicates([0, 0, 1, 2]) == [0, 1, 2]


def test_remove_duplicates_negative_numbers():
    assert remove_duplicates([-1, -2, -1, -3]) == [-1, -2, -3]


def test_remove_duplicates_negative_and_positive():
    assert remove_duplicates([-1, 1, -1, 1, 0]) == [-1, 1, 0]


def test_remove_duplicates_returns_new_list():
    original = [1, 2, 3]
    result = remove_duplicates(original)
    assert result == [1, 2, 3]
    assert result is not original


def test_remove_duplicates_large_list():
    items = list(range(100)) + list(range(100))
    assert remove_duplicates(items) == list(range(100))


def test_remove_duplicates_none_elements():
    assert remove_duplicates([None, None, 1, 2]) == [None, 1, 2]


def test_remove_duplicates_with_wrong_type_unhashable_list():
    with pytest.raises(TypeError):
        remove_duplicates([[1, 2], [1, 2]])


def test_remove_duplicates_with_wrong_type_unhashable_dict():
    with pytest.raises(TypeError):
        remove_duplicates([{"a": 1}, {"a": 1}])


def test_remove_duplicates_with_none_input():
    with pytest.raises((TypeError, AttributeError)):
        remove_duplicates(None)


def test_remove_duplicates_with_integer_input():
    with pytest.raises((TypeError, AttributeError)):
        remove_duplicates(42)


def test_remove_duplicates_with_string_input():
    result = remove_duplicates("aabbcc")
    assert result == ["a", "b", "c"]


def test_remove_duplicates_consecutive_duplicates():
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_remove_duplicates_non_consecutive_duplicates():
    assert remove_duplicates([1, 2, 1, 3, 2, 4]) == [1, 2, 3, 4]
