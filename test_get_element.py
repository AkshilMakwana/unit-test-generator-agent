from validators import get_element

import pytest


def test_get_element_first_element():
    result = get_element([1, 2, 3], 0)
    assert result == 1


def test_get_element_last_element():
    result = get_element([1, 2, 3], 2)
    assert result == 3


def test_get_element_middle_element():
    result = get_element([10, 20, 30, 40], 2)
    assert result == 30


def test_get_element_single_element_list():
    result = get_element([42], 0)
    assert result == 42


def test_get_element_string_elements():
    result = get_element(["a", "b", "c"], 1)
    assert result == "b"


def test_get_element_mixed_types():
    result = get_element([1, "hello", 3.14, True], 2)
    assert result == 3.14


def test_get_element_nested_list():
    result = get_element([[1, 2], [3, 4], [5, 6]], 1)
    assert result == [3, 4]


def test_get_element_none_in_list():
    result = get_element([None, 1, 2], 0)
    assert result is None


def test_get_element_boolean_elements():
    result = get_element([True, False, True], 1)
    assert result == False


def test_get_element_large_list():
    lst = list(range(1000))
    result = get_element(lst, 999)
    assert result == 999


def test_get_element_index_zero_on_two_element_list():
    result = get_element([100, 200], 0)
    assert result == 100


def test_get_element_index_one_on_two_element_list():
    result = get_element([100, 200], 1)
    assert result == 200


def test_get_element_raises_value_error_on_empty_list():
    with pytest.raises(ValueError) as exc_info:
        get_element([], 0)
    assert str(exc_info.value) == "List is empty"


def test_get_element_raises_value_error_on_empty_list_any_index():
    with pytest.raises(ValueError) as exc_info:
        get_element([], 5)
    assert str(exc_info.value) == "List is empty"


def test_get_element_raises_index_error_when_index_too_large():
    with pytest.raises(IndexError) as exc_info:
        get_element([1, 2, 3], 3)
    assert str(exc_info.value) == "Index 3 is out of range for list of length 3"


def test_get_element_raises_index_error_when_index_much_too_large():
    with pytest.raises(IndexError) as exc_info:
        get_element([1, 2, 3], 100)
    assert str(exc_info.value) == "Index 100 is out of range for list of length 3"


def test_get_element_raises_index_error_when_index_negative():
    with pytest.raises(IndexError) as exc_info:
        get_element([1, 2, 3], -1)
    assert str(exc_info.value) == "Index -1 is out of range for list of length 3"


def test_get_element_raises_index_error_when_index_negative_large():
    with pytest.raises(IndexError) as exc_info:
        get_element([1, 2, 3], -10)
    assert str(exc_info.value) == "Index -10 is out of range for list of length 3"


def test_get_element_raises_index_error_single_element_out_of_range():
    with pytest.raises(IndexError) as exc_info:
        get_element([42], 1)
    assert str(exc_info.value) == "Index 1 is out of range for list of length 1"


def test_get_element_raises_index_error_zero_index_negative():
    with pytest.raises(IndexError) as exc_info:
        get_element([1, 2, 3], -5)
    assert str(exc_info.value) == "Index -5 is out of range for list of length 3"


def test_get_element_with_zero_index():
    result = get_element([99], 0)
    assert result == 99


def test_get_element_float_elements():
    result = get_element([1.1, 2.2, 3.3], 2)
    assert result == 3.3


def test_get_element_tuple_elements():
    result = get_element([(1, 2), (3, 4)], 0)
    assert result == (1, 2)
