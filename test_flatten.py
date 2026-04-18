from list_utils import flatten

import pytest


def test_flatten_example_from_docstring():
    assert flatten([1, [2, 3], [4, [5]]]) == [1, 2, 3, 4, 5]


def test_flatten_single_level_list():
    assert flatten([1, 2, 3]) == [1, 2, 3]


def test_flatten_two_level_nesting():
    assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]


def test_flatten_three_level_nesting():
    assert flatten([[[1, 2]], [3, [4]]]) == [1, 2, 3, 4]


def test_flatten_mixed_nested_and_flat():
    assert flatten([1, [2, 3], 4, [5, 6]]) == [1, 2, 3, 4, 5, 6]


def test_flatten_deeply_nested():
    assert flatten([[[[[1]]]]]) == [1]


def test_flatten_strings():
    assert flatten(["a", ["b", "c"], ["d"]]) == ["a", "b", "c", "d"]


def test_flatten_mixed_types():
    assert flatten([1, ["two", 3.0], [True]]) == [1, "two", 3.0, True]


def test_flatten_already_flat_integers():
    assert flatten([10, 20, 30, 40]) == [10, 20, 30, 40]


def test_flatten_single_element():
    assert flatten([42]) == [42]


def test_flatten_single_nested_element():
    assert flatten([[42]]) == [42]


def test_flatten_empty_list():
    assert flatten([]) == []


def test_flatten_list_with_empty_sublists():
    assert flatten([[], [], []]) == []


def test_flatten_mixed_empty_and_nonempty_sublists():
    assert flatten([[], [1], [], [2, 3]]) == [1, 2, 3]


def test_flatten_nested_empty_lists():
    assert flatten([[[]]]) == []


def test_flatten_zero():
    assert flatten([0]) == [0]


def test_flatten_zero_in_nested():
    assert flatten([0, [0, 0]]) == [0, 0, 0]


def test_flatten_negative_numbers():
    assert flatten([-1, [-2, -3], [-4, [-5]]]) == [-1, -2, -3, -4, -5]


def test_flatten_negative_and_positive():
    assert flatten([-1, [2, -3], [4, [-5]]]) == [-1, 2, -3, 4, -5]


def test_flatten_floats():
    assert flatten([1.1, [2.2, 3.3]]) == [1.1, 2.2, 3.3]


def test_flatten_none_as_element():
    assert flatten([None, [None, None]]) == [None, None, None]


def test_flatten_boolean_elements():
    assert flatten([True, [False, True]]) == [True, False, True]


def test_flatten_large_flat_list():
    input_list = list(range(1000))
    assert flatten(input_list) == list(range(1000))


def test_flatten_large_nested_list():
    nested = [[i] for i in range(100)]
    assert flatten(nested) == list(range(100))


def test_flatten_single_string_element():
    assert flatten(["hello"]) == ["hello"]


def test_flatten_dict_as_element():
    assert flatten([{"a": 1}, [{"b": 2}]]) == [{"a": 1}, {"b": 2}]


def test_flatten_tuple_as_element():
    assert flatten([(1, 2), [(3, 4)]]) == [(1, 2), (3, 4)]


def test_flatten_does_not_flatten_tuples():
    assert flatten([(1, 2, 3)]) == [(1, 2, 3)]


def test_flatten_returns_list_type():
    result = flatten([1, [2, 3]])
    assert type(result) is list


def test_flatten_returns_empty_list_type():
    result = flatten([])
    assert type(result) is list


def test_flatten_does_not_modify_input():
    original = [1, [2, 3], [4, [5]]]
    original_copy = [1, [2, 3], [4, [5]]]
    flatten(original)
    assert original == original_copy
