from validators import parse_age
import pytest


def test_parse_age_typical_adult():
    result = parse_age("30")
    assert result == 30


def test_parse_age_young_child():
    result = parse_age("5")
    assert result == 5


def test_parse_age_teenager():
    result = parse_age("17")
    assert result == 17


def test_parse_age_senior():
    result = parse_age("85")
    assert result == 85


def test_parse_age_returns_int_type():
    result = parse_age("25")
    assert type(result) is int


def test_parse_age_zero():
    result = parse_age("0")
    assert result == 0


def test_parse_age_maximum_valid():
    result = parse_age("120")
    assert result == 120


def test_parse_age_one():
    result = parse_age("1")
    assert result == 1


def test_parse_age_119():
    result = parse_age("119")
    assert result == 119


def test_parse_age_fifty():
    result = parse_age("50")
    assert result == 50


def test_parse_age_non_numeric_string_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("abc")


def test_parse_age_non_numeric_string_error_message():
    with pytest.raises(ValueError, match="Cannot convert 'abc' to an integer"):
        parse_age("abc")


def test_parse_age_empty_string_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("")


def test_parse_age_empty_string_error_message():
    with pytest.raises(ValueError, match="Cannot convert '' to an integer"):
        parse_age("")


def test_parse_age_float_string_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("3.5")


def test_parse_age_float_string_error_message():
    with pytest.raises(ValueError, match="Cannot convert '3.5' to an integer"):
        parse_age("3.5")


def test_parse_age_special_characters_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("!@#")


def test_parse_age_space_string_raises_value_error():
    with pytest.raises(ValueError):
        parse_age(" ")


def test_parse_age_negative_number_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("-1")


def test_parse_age_negative_number_error_message():
    with pytest.raises(ValueError, match="Age -1 is out of valid range"):
        parse_age("-1")


def test_parse_age_above_maximum_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("121")


def test_parse_age_above_maximum_error_message():
    with pytest.raises(ValueError, match="Age 121 is out of valid range"):
        parse_age("121")


def test_parse_age_large_number_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("999")


def test_parse_age_large_number_error_message():
    with pytest.raises(ValueError, match="Age 999 is out of valid range"):
        parse_age("999")


def test_parse_age_none_raises_value_error():
    with pytest.raises(ValueError):
        parse_age(None)


def test_parse_age_none_error_message():
    with pytest.raises(ValueError, match="Cannot convert 'None' to an integer"):
        parse_age(None)


def test_parse_age_list_raises_value_error():
    with pytest.raises(ValueError):
        parse_age([])


def test_parse_age_list_error_message():
    with pytest.raises(ValueError, match="Cannot convert"):
        parse_age([])


def test_parse_age_integer_input_raises_value_error():
    with pytest.raises(ValueError):
        parse_age(25)


def test_parse_age_negative_large_raises_value_error():
    with pytest.raises(ValueError):
        parse_age("-100")


def test_parse_age_negative_large_error_message():
    with pytest.raises(ValueError, match="Age -100 is out of valid range"):
        parse_age("-100")


def test_parse_age_word_age_raises_value_error():
    with pytest.raises(ValueError, match="Cannot convert 'twenty' to an integer"):
        parse_age("twenty")


def test_parse_age_mixed_alphanumeric_raises_value_error():
    with pytest.raises(ValueError, match="Cannot convert '12abc' to an integer"):
        parse_age("12abc")
