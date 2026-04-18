"""Unit tests for math_utils.divide."""

import pytest

from math_utils import divide


# --- Happy path ---


def test_divide_two_positive_numbers():
    assert divide(10.0, 2.0) == 5.0


def test_divide_integer_like_floats_exact():
    assert divide(7.5, 2.5) == 3.0


def test_divide_result_matches_python_float_division():
    assert divide(1.0, 3.0) == 1.0 / 3.0


def test_divide_negative_divisor():
    assert divide(10.0, -2.0) == -5.0


def test_divide_negative_dividend():
    assert divide(-10.0, 2.0) == -5.0


def test_divide_both_negative():
    assert divide(-10.0, -2.0) == 5.0


def test_divide_zero_numerator():
    assert divide(0.0, 5.0) == 0.0


def test_divide_fractional_result():
    assert divide(1.0, 4.0) == 0.25


# --- Edge cases ---


def test_divide_very_small_nonzero_divisor():
    assert divide(1.0, 1e-308) == 1.0 / 1e-308


def test_divide_negative_zero_divisor_raises():
    # -0.0 == 0 is True in Python, so this must raise like b == 0.
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(1.0, -0.0)


def test_divide_none_as_dividend_raises_type_error():
    with pytest.raises(TypeError):
        divide(None, 2.0)


def test_divide_none_as_divisor_raises_type_error():
    with pytest.raises(TypeError):
        divide(2.0, None)


def test_divide_string_operand_raises_type_error():
    with pytest.raises(TypeError):
        divide("10", 2.0)


# --- Documented exceptions ---


def test_divide_by_zero_integer_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(1.0, 0)


def test_divide_by_zero_float_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(1.0, 0.0)
