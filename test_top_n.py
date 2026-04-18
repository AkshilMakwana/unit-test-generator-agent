from list_utils import top_n
import pytest


def test_top_1_returns_largest():
    result = top_n([3, 1, 4, 1, 5, 9, 2, 6], 1)
    assert result == [9]


def test_top_3_returns_three_largest():
    result = top_n([3, 1, 4, 1, 5, 9, 2, 6], 3)
    assert result == [9, 6, 5]


def test_top_n_equal_to_list_length():
    result = top_n([5, 3, 1], 3)
    assert result == [5, 3, 1]


def test_top_n_greater_than_list_length_returns_all():
    result = top_n([2, 1, 3], 10)
    assert result == [3, 2, 1]


def test_top_n_with_negative_numbers():
    result = top_n([-1, -5, -3, -2], 2)
    assert result == [-1, -2]


def test_top_n_with_mixed_positive_negative():
    result = top_n([-10, 0, 5, -3, 7], 3)
    assert result == [7, 5, 0]


def test_top_n_with_duplicates():
    result = top_n([4, 4, 4, 1, 2], 3)
    assert result == [4, 4, 4]


def test_top_n_single_element_list():
    result = top_n([42], 1)
    assert result == [42]


def test_top_n_with_floats():
    result = top_n([1.5, 3.7, 2.2, 0.8], 2)
    assert result == [3.7, 2.2]


def test_top_n_with_strings():
    result = top_n(["banana", "apple", "cherry", "date"], 2)
    assert result == ["date", "cherry"]


def test_top_n_already_sorted_descending():
    result = top_n([9, 7, 5, 3, 1], 3)
    assert result == [9, 7, 5]


def test_top_n_already_sorted_ascending():
    result = top_n([1, 3, 5, 7, 9], 2)
    assert result == [9, 7]


def test_top_n_with_zeros():
    result = top_n([0, 0, 0], 2)
    assert result == [0, 0]


def test_top_n_returns_list_type():
    result = top_n([1, 2, 3], 2)
    assert isinstance(result, list)


def test_top_n_n_equals_1_with_one_element():
    result = top_n([100], 1)
    assert result == [100]


def test_top_n_large_n_with_single_element():
    result = top_n([7], 100)
    assert result == [7]


def test_raises_value_error_for_empty_list():
    with pytest.raises(ValueError):
        top_n([], 3)


def test_raises_value_error_for_empty_list_message():
    with pytest.raises(ValueError, match="List cannot be empty"):
        top_n([], 1)


def test_raises_value_error_for_n_less_than_1_zero():
    with pytest.raises(ValueError):
        top_n([1, 2, 3], 0)


def test_raises_value_error_for_n_less_than_1_negative():
    with pytest.raises(ValueError):
        top_n([1, 2, 3], -5)


def test_raises_value_error_for_n_zero_message():
    with pytest.raises(ValueError, match="n must be at least 1"):
        top_n([1, 2, 3], 0)


def test_raises_value_error_for_n_negative_message():
    with pytest.raises(ValueError, match="n must be at least 1"):
        top_n([1, 2, 3], -1)


def test_raises_value_error_empty_list_takes_priority_over_invalid_n():
    with pytest.raises(ValueError, match="List cannot be empty"):
        top_n([], 0)


def test_top_n_does_not_modify_original_list():
    original = [3, 1, 4, 1, 5]
    top_n(original, 2)
    assert original == [3, 1, 4, 1, 5]


def test_top_n_with_two_elements_n_1():
    result = top_n([10, 20], 1)
    assert result == [20]


def test_top_n_with_two_elements_n_2():
    result = top_n([10, 20], 2)
    assert result == [20, 10]
