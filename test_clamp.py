from math_utils import clamp

import pytest


def test_clamp_value_within_range():
    result = clamp(5.0, 0.0, 10.0)
    assert result == 5.0


def test_clamp_value_at_minimum():
    result = clamp(0.0, 0.0, 10.0)
    assert result == 0.0


def test_clamp_value_at_maximum():
    result = clamp(10.0, 0.0, 10.0)
    assert result == 10.0


def test_clamp_value_below_minimum():
    result = clamp(-5.0, 0.0, 10.0)
    assert result == 0.0


def test_clamp_value_above_maximum():
    result = clamp(15.0, 0.0, 10.0)
    assert result == 10.0


def test_clamp_integer_inputs():
    result = clamp(5, 0, 10)
    assert result == 5


def test_clamp_integer_below_minimum():
    result = clamp(-1, 0, 10)
    assert result == 0


def test_clamp_integer_above_maximum():
    result = clamp(11, 0, 10)
    assert result == 10


def test_clamp_float_precision():
    result = clamp(3.14159, 0.0, 3.0)
    assert result == 3.0


def test_clamp_float_precision_within_range():
    result = clamp(2.71828, 0.0, 3.0)
    assert result == 2.71828


def test_clamp_negative_range():
    result = clamp(-5.0, -10.0, -1.0)
    assert result == -5.0


def test_clamp_negative_range_below_minimum():
    result = clamp(-15.0, -10.0, -1.0)
    assert result == -10.0


def test_clamp_negative_range_above_maximum():
    result = clamp(0.0, -10.0, -1.0)
    assert result == -1.0


def test_clamp_zero_value():
    result = clamp(0.0, -5.0, 5.0)
    assert result == 0.0


def test_clamp_zero_min_and_max():
    result = clamp(0.0, 0.0, 0.0)
    assert result == 0.0


def test_clamp_zero_min_and_max_positive_value():
    result = clamp(5.0, 0.0, 0.0)
    assert result == 0.0


def test_clamp_zero_min_and_max_negative_value():
    result = clamp(-5.0, 0.0, 0.0)
    assert result == 0.0


def test_clamp_min_equals_max():
    result = clamp(7.0, 3.0, 3.0)
    assert result == 3.0


def test_clamp_large_positive_values():
    result = clamp(1e10, 0.0, 1e9)
    assert result == 1e9


def test_clamp_large_negative_values():
    result = clamp(-1e10, -1e9, 0.0)
    assert result == -1e9


def test_clamp_value_exactly_at_float_boundary():
    result = clamp(1.0000000001, 0.0, 1.0)
    assert result == 1.0


def test_clamp_negative_value_zero_range():
    result = clamp(-1.0, 0.0, 10.0)
    assert result == 0.0


def test_clamp_with_wrong_type_string_value():
    with pytest.raises(TypeError):
        clamp("five", 0.0, 10.0)


def test_clamp_with_wrong_type_string_min():
    with pytest.raises(TypeError):
        clamp(5.0, "zero", 10.0)


def test_clamp_with_wrong_type_string_max():
    with pytest.raises(TypeError):
        clamp(5.0, 0.0, "ten")


def test_clamp_with_none_value():
    with pytest.raises(TypeError):
        clamp(None, 0.0, 10.0)


def test_clamp_with_none_min():
    with pytest.raises(TypeError):
        clamp(5.0, None, 10.0)


def test_clamp_with_none_max():
    with pytest.raises(TypeError):
        clamp(5.0, 0.0, None)


def test_clamp_with_list_value():
    with pytest.raises(TypeError):
        clamp([5.0], 0.0, 10.0)


def test_clamp_with_empty_list_value():
    with pytest.raises(TypeError):
        clamp([], 0.0, 10.0)


def test_clamp_return_type_is_float():
    result = clamp(5.0, 0.0, 10.0)
    assert isinstance(result, float)


def test_clamp_return_type_is_numeric_with_int_input():
    result = clamp(5, 0, 10)
    assert result == 5


def test_clamp_very_small_positive_value():
    result = clamp(1e-10, 0.0, 1.0)
    assert result == 1e-10


def test_clamp_very_small_positive_value_below_min():
    result = clamp(-1e-10, 0.0, 1.0)
    assert result == 0.0
