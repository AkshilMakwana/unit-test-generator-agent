from math_utils import multiply

import pytest


def test_multiply_two_positive_integers():
    result = multiply(3.0, 4.0)
    assert result == 12.0


def test_multiply_two_positive_floats():
    result = multiply(2.5, 4.0)
    assert result == 10.0


def test_multiply_positive_and_negative():
    result = multiply(5.0, -3.0)
    assert result == -15.0


def test_multiply_two_negative_numbers():
    result = multiply(-4.0, -2.0)
    assert result == 8.0


def test_multiply_by_one():
    result = multiply(7.0, 1.0)
    assert result == 7.0


def test_multiply_by_one_reversed():
    result = multiply(1.0, 9.0)
    assert result == 9.0


def test_multiply_large_numbers():
    result = multiply(1000.0, 2000.0)
    assert result == 2000000.0


def test_multiply_small_floats():
    result = multiply(0.1, 0.2)
    assert result == pytest.approx(0.02)


def test_multiply_fractional_numbers():
    result = multiply(1.5, 2.5)
    assert result == 3.75


def test_multiply_by_zero():
    result = multiply(0.0, 5.0)
    assert result == 0.0


def test_multiply_zero_by_zero():
    result = multiply(0.0, 0.0)
    assert result == 0.0


def test_multiply_zero_first_arg():
    result = multiply(0.0, -99.0)
    assert result == 0.0


def test_multiply_negative_float():
    result = multiply(-1.5, 4.0)
    assert result == -6.0


def test_multiply_both_negative_floats():
    result = multiply(-2.5, -4.0)
    assert result == 10.0


def test_multiply_integer_inputs():
    result = multiply(3, 4)
    assert result == 12


def test_multiply_mixed_int_float():
    result = multiply(3, 2.5)
    assert result == 7.5


def test_multiply_with_wrong_type_string_raises():
    with pytest.raises(TypeError):
        multiply("a", 2.0)


def test_multiply_with_wrong_type_string_second_arg_raises():
    with pytest.raises(TypeError):
        multiply(2.0, "b")


def test_multiply_with_none_first_arg_raises():
    with pytest.raises(TypeError):
        multiply(None, 2.0)


def test_multiply_with_none_second_arg_raises():
    with pytest.raises(TypeError):
        multiply(2.0, None)


def test_multiply_with_list_raises():
    with pytest.raises(TypeError):
        multiply([], 2.0)


def test_multiply_with_dict_raises():
    with pytest.raises(TypeError):
        multiply({}, 2.0)


def test_multiply_returns_float_type():
    result = multiply(2.0, 3.0)
    assert isinstance(result, float)


def test_multiply_commutativity():
    result_a = multiply(3.0, 7.0)
    result_b = multiply(7.0, 3.0)
    assert result_a == result_b


def test_multiply_very_small_numbers():
    result = multiply(0.001, 0.001)
    assert result == pytest.approx(0.000001)


def test_multiply_negative_by_zero():
    result = multiply(-5.0, 0.0)
    assert result == 0.0
