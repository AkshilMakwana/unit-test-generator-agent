from math_utils import add

import pytest


def test_add_two_positive_integers():
    result = add(2, 3)
    assert result == 5


def test_add_positive_and_zero():
    result = add(5, 0)
    assert result == 5


def test_add_zero_and_positive():
    result = add(0, 7)
    assert result == 7


def test_add_two_zeros():
    result = add(0, 0)
    assert result == 0


def test_add_two_negative_integers():
    result = add(-3, -4)
    assert result == -7


def test_add_negative_and_positive():
    result = add(-10, 5)
    assert result == -5


def test_add_positive_and_negative():
    result = add(10, -3)
    assert result == 7


def test_add_large_positive_integers():
    result = add(1000000, 2000000)
    assert result == 3000000


def test_add_large_negative_integers():
    result = add(-1000000, -2000000)
    assert result == -3000000


def test_add_negative_and_positive_resulting_in_zero():
    result = add(-5, 5)
    assert result == 0


def test_add_one_and_one():
    result = add(1, 1)
    assert result == 2


def test_add_with_none_a_raises_type_error():
    with pytest.raises(TypeError):
        add(None, 1)


def test_add_with_none_b_raises_type_error():
    with pytest.raises(TypeError):
        add(1, None)


def test_add_with_both_none_raises_type_error():
    with pytest.raises(TypeError):
        add(None, None)


def test_add_with_string_a_raises_type_error():
    with pytest.raises(TypeError):
        add("2", 3)


def test_add_with_string_b_raises_type_error():
    with pytest.raises(TypeError):
        add(2, "3")


def test_add_with_list_a_raises_type_error():
    with pytest.raises(TypeError):
        add([], 1)


def test_add_with_empty_list_b_raises_type_error():
    with pytest.raises(TypeError):
        add(1, [])


def test_add_with_float_a_raises_type_error():
    with pytest.raises(TypeError):
        add(1.5, 2)


def test_add_with_float_b_raises_type_error():
    with pytest.raises(TypeError):
        add(2, 1.5)


def test_add_with_dict_raises_type_error():
    with pytest.raises(TypeError):
        add({}, 1)


def test_add_returns_int_type():
    result = add(3, 4)
    assert isinstance(result, int)


def test_add_negative_result():
    result = add(-100, 50)
    assert result == -50


def test_add_single_digit_boundary():
    result = add(9, 1)
    assert result == 10
