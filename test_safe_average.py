from list_utils import safe_average

import pytest


def test_average_of_positive_integers():
    result = safe_average([1, 2, 3, 4, 5])
    assert result == 3.0


def test_average_of_two_numbers():
    result = safe_average([10, 20])
    assert result == 15.0


def test_average_of_floats():
    result = safe_average([1.5, 2.5, 3.0])
    assert result == pytest.approx(2.3333333333333335)


def test_average_of_mixed_int_and_float():
    result = safe_average([1, 2.0, 3])
    assert result == 2.0


def test_average_of_single_element():
    result = safe_average([42])
    assert result == 42.0


def test_average_of_large_numbers():
    result = safe_average([1000000, 2000000, 3000000])
    assert result == 2000000.0


def test_average_returns_float():
    result = safe_average([4, 8])
    assert isinstance(result, float)


def test_average_of_negative_numbers():
    result = safe_average([-1, -2, -3])
    assert result == -2.0


def test_average_of_mixed_positive_and_negative():
    result = safe_average([-5, 5])
    assert result == 0.0


def test_average_with_zero():
    result = safe_average([0, 0, 0])
    assert result == 0.0


def test_average_with_zero_in_list():
    result = safe_average([0, 10, 20])
    assert result == 10.0


def test_average_of_identical_values():
    result = safe_average([7, 7, 7, 7])
    assert result == 7.0


def test_average_with_negative_float():
    result = safe_average([-1.5, -2.5])
    assert result == pytest.approx(-2.0)


def test_average_of_two_element_float_list():
    result = safe_average([0.1, 0.3])
    assert result == pytest.approx(0.2)


def test_raises_value_error_for_empty_list():
    with pytest.raises(ValueError) as exc_info:
        safe_average([])
    assert str(exc_info.value) == "List cannot be empty"


def test_raises_type_error_for_string_element():
    with pytest.raises(TypeError) as exc_info:
        safe_average([1, 2, "three"])
    assert "All elements must be numbers" in str(exc_info.value)


def test_raises_type_error_for_all_strings():
    with pytest.raises(TypeError):
        safe_average(["a", "b", "c"])


def test_raises_type_error_for_none_element():
    with pytest.raises(TypeError) as exc_info:
        safe_average([1, None, 3])
    assert "All elements must be numbers" in str(exc_info.value)


def test_raises_type_error_for_list_element():
    with pytest.raises(TypeError) as exc_info:
        safe_average([1, [2, 3], 4])
    assert "All elements must be numbers" in str(exc_info.value)


def test_raises_type_error_for_dict_element():
    with pytest.raises(TypeError):
        safe_average([1, {"key": "value"}, 3])


def test_raises_type_error_for_bool_false():
    with pytest.raises(TypeError):
        safe_average([1, False, 3])


def test_raises_type_error_for_bool_true():
    with pytest.raises(TypeError):
        safe_average([True, 2, 3])


def test_raises_type_error_message_contains_type():
    with pytest.raises(TypeError) as exc_info:
        safe_average([1, "bad", 3])
    assert "<class 'str'>" in str(exc_info.value)


def test_raises_value_error_not_type_error_for_empty():
    with pytest.raises(ValueError):
        safe_average([])


def test_average_with_very_small_floats():
    result = safe_average([0.001, 0.002, 0.003])
    assert result == pytest.approx(0.002)


def test_average_of_single_negative():
    result = safe_average([-99])
    assert result == -99.0


def test_average_of_single_zero():
    result = safe_average([0])
    assert result == 0.0
