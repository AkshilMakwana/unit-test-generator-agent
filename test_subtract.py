from math_utils import subtract

import pytest


def test_subtract_positive_numbers():
    result = subtract(10, 3)
    assert result == 7


def test_subtract_returns_int():
    result = subtract(10, 3)
    assert isinstance(result, int)


def test_subtract_larger_minus_smaller():
    result = subtract(100, 40)
    assert result == 60


def test_subtract_same_numbers():
    result = subtract(5, 5)
    assert result == 0


def test_subtract_zero_from_number():
    result = subtract(7, 0)
    assert result == 7


def test_subtract_number_from_zero():
    result = subtract(0, 7)
    assert result == -7


def test_subtract_both_zeros():
    result = subtract(0, 0)
    assert result == 0


def test_subtract_negative_numbers():
    result = subtract(-3, -7)
    assert result == 4


def test_subtract_positive_and_negative():
    result = subtract(5, -3)
    assert result == 8


def test_subtract_negative_and_positive():
    result = subtract(-5, 3)
    assert result == -8


def test_subtract_large_numbers():
    result = subtract(1000000, 999999)
    assert result == 1


def test_subtract_results_in_negative():
    result = subtract(3, 10)
    assert result == -7


def test_subtract_with_none_raises():
    with pytest.raises(TypeError):
        subtract(None, 5)


def test_subtract_second_arg_none_raises():
    with pytest.raises(TypeError):
        subtract(5, None)


def test_subtract_both_none_raises():
    with pytest.raises(TypeError):
        subtract(None, None)


def test_subtract_with_string_raises():
    with pytest.raises(TypeError):
        subtract("a", 5)


def test_subtract_second_arg_string_raises():
    with pytest.raises(TypeError):
        subtract(5, "b")


def test_subtract_with_list_raises():
    with pytest.raises(TypeError):
        subtract([], 5)


def test_subtract_with_empty_list_raises():
    with pytest.raises(TypeError):
        subtract(5, [])


def test_subtract_with_float_first_arg():
    result = subtract(5.0, 2)
    assert result == 3.0


def test_subtract_with_float_second_arg():
    result = subtract(5, 2.0)
    assert result == 3.0


def test_subtract_min_int():
    result = subtract(-2147483648, 1)
    assert result == -2147483649


def test_subtract_max_int():
    result = subtract(2147483647, 1)
    assert result == 2147483646
