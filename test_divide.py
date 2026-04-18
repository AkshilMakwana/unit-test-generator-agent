from math_utils import divide

import pytest


def test_divide_positive_numbers():
    result = divide(10.0, 2.0)
    assert result == 5.0


def test_divide_integers():
    result = divide(9, 3)
    assert result == 3.0


def test_divide_float_result():
    result = divide(7.0, 2.0)
    assert result == 3.5


def test_divide_negative_dividend():
    result = divide(-10.0, 2.0)
    assert result == -5.0


def test_divide_negative_divisor():
    result = divide(10.0, -2.0)
    assert result == -5.0


def test_divide_both_negative():
    result = divide(-10.0, -2.0)
    assert result == 5.0


def test_divide_zero_dividend():
    result = divide(0.0, 5.0)
    assert result == 0.0


def test_divide_large_numbers():
    result = divide(1000000.0, 1000.0)
    assert result == 1000.0


def test_divide_small_float():
    result = divide(0.1, 0.1)
    assert result == pytest.approx(1.0)


def test_divide_fractional_inputs():
    result = divide(1.0, 4.0)
    assert result == 0.25


def test_divide_by_one():
    result = divide(42.0, 1.0)
    assert result == 42.0


def test_divide_by_negative_one():
    result = divide(42.0, -1.0)
    assert result == -42.0


def test_divide_returns_float():
    result = divide(10, 4)
    assert isinstance(result, float)


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(10.0, 0)


def test_divide_by_zero_float_raises():
    with pytest.raises(ZeroDivisionError):
        divide(5.0, 0.0)


def test_divide_by_zero_message():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(1.0, 0)


def test_divide_zero_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(0.0, 0.0)


def test_divide_negative_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(-5.0, 0)


def test_divide_wrong_type_string_a():
    with pytest.raises(TypeError):
        divide("10", 2.0)


def test_divide_wrong_type_string_b():
    with pytest.raises(TypeError):
        divide(10.0, "2")


def test_divide_none_a():
    with pytest.raises(TypeError):
        divide(None, 2.0)


def test_divide_none_b():
    with pytest.raises(TypeError):
        divide(10.0, None)


def test_divide_empty_list_a():
    with pytest.raises(TypeError):
        divide([], 2.0)


def test_divide_empty_list_b():
    with pytest.raises(TypeError):
        divide(10.0, [])
