from list_utils import count_occurrences

import pytest


def test_single_element():
    assert count_occurrences([1]) == {1: 1}


def test_all_unique_elements():
    assert count_occurrences([1, 2, 3]) == {1: 1, 2: 1, 3: 1}


def test_repeated_elements():
    assert count_occurrences([1, 1, 2, 2, 3]) == {1: 2, 2: 2, 3: 1}


def test_all_same_elements():
    assert count_occurrences([5, 5, 5, 5]) == {5: 4}


def test_string_elements():
    assert count_occurrences(["a", "b", "a", "c", "b", "a"]) == {"a": 3, "b": 2, "c": 1}


def test_mixed_types():
    assert count_occurrences([1, "a", 1, "a", 2]) == {1: 2, "a": 2, 2: 1}


def test_boolean_elements():
    assert count_occurrences([True, False, True, True]) == {True: 3, False: 1}


def test_negative_numbers():
    assert count_occurrences([-1, -2, -1, -3, -2, -1]) == {-1: 3, -2: 2, -3: 1}


def test_zero_in_list():
    assert count_occurrences([0, 0, 1, 0]) == {0: 3, 1: 1}


def test_float_elements():
    assert count_occurrences([1.5, 2.5, 1.5]) == {1.5: 2, 2.5: 1}


def test_large_list():
    items = [1] * 1000 + [2] * 500
    assert count_occurrences(items) == {1: 1000, 2: 500}


def test_tuple_elements():
    assert count_occurrences([(1, 2), (1, 2), (3, 4)]) == {(1, 2): 2, (3, 4): 1}


def test_none_in_list():
    assert count_occurrences([None, None, 1]) == {None: 2, 1: 1}


def test_empty_list():
    assert count_occurrences([]) == {}


def test_single_none_element():
    assert count_occurrences([None]) == {None: 1}


def test_single_zero():
    assert count_occurrences([0]) == {0: 1}


def test_single_negative():
    assert count_occurrences([-1]) == {-1: 1}


def test_wrong_type_string_input():
    with pytest.raises(TypeError):
        count_occurrences("not a list")


def test_wrong_type_int_input():
    with pytest.raises(TypeError):
        count_occurrences(42)


def test_wrong_type_none_input():
    with pytest.raises(TypeError):
        count_occurrences(None)


def test_wrong_type_dict_input():
    with pytest.raises(TypeError):
        count_occurrences({"key": "value"})


def test_return_type_is_dict():
    result = count_occurrences([1, 2, 3])
    assert type(result) == dict


def test_count_is_exact_for_each_key():
    result = count_occurrences(["x", "y", "x", "z", "y", "x"])
    assert result["x"] == 3
    assert result["y"] == 2
    assert result["z"] == 1


def test_number_of_keys():
    result = count_occurrences([1, 1, 2, 3, 3, 3])
    assert len(result) == 3


def test_mixed_int_and_float():
    result = count_occurrences([1, 1.0, 2])
    assert result[1] == 2
    assert result[2] == 1
