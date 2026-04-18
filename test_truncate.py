from string_utils import truncate
import pytest


def test_truncate_short_text_unchanged():
    result = truncate("hello", 10)
    assert result == "hello"


def test_truncate_exact_length_unchanged():
    result = truncate("hello", 5)
    assert result == "hello"


def test_truncate_long_text_appends_ellipsis():
    result = truncate("hello world", 5)
    assert result == "hello..."


def test_truncate_single_character():
    result = truncate("a", 1)
    assert result == "a"


def test_truncate_to_one_character():
    result = truncate("hello", 1)
    assert result == "h..."


def test_truncate_empty_string():
    result = truncate("", 5)
    assert result == ""


def test_truncate_empty_string_max_length_one():
    result = truncate("", 1)
    assert result == ""


def test_truncate_long_text_to_three():
    result = truncate("abcdefgh", 3)
    assert result == "abc..."


def test_truncate_text_with_spaces():
    result = truncate("hello world foo", 11)
    assert result == "hello world"


def test_truncate_text_with_spaces_cut():
    result = truncate("hello world foo", 5)
    assert result == "hello..."


def test_truncate_unicode_text():
    result = truncate("héllo", 3)
    assert result == "hél..."


def test_truncate_unicode_text_fits():
    result = truncate("héllo", 5)
    assert result == "héllo"


def test_truncate_newline_in_text():
    result = truncate("line1\nline2", 5)
    assert result == "line1..."


def test_truncate_max_length_equals_text_length():
    result = truncate("exact", 5)
    assert result == "exact"


def test_truncate_max_length_one_more_than_text():
    result = truncate("hi", 3)
    assert result == "hi"


def test_truncate_large_max_length():
    result = truncate("short", 1000)
    assert result == "short"


def test_truncate_raises_value_error_for_zero():
    with pytest.raises(ValueError):
        truncate("hello", 0)


def test_truncate_raises_value_error_for_negative():
    with pytest.raises(ValueError):
        truncate("hello", -1)


def test_truncate_raises_value_error_for_large_negative():
    with pytest.raises(ValueError):
        truncate("hello", -100)


def test_truncate_raises_value_error_message_zero():
    with pytest.raises(ValueError, match="max_length must be at least 1"):
        truncate("hello", 0)


def test_truncate_raises_value_error_message_negative():
    with pytest.raises(ValueError, match="max_length must be at least 1"):
        truncate("hello", -5)


def test_truncate_wrong_type_text_raises():
    with pytest.raises((TypeError, AttributeError)):
        truncate(None, 5)


def test_truncate_wrong_type_max_length_raises():
    with pytest.raises(TypeError):
        truncate("hello", "5")


def test_truncate_wrong_type_max_length_float_raises():
    with pytest.raises(TypeError):
        truncate("hello", 5.0)


def test_truncate_returns_string_type():
    result = truncate("hello world", 5)
    assert type(result) is str


def test_truncate_returns_string_type_no_cut():
    result = truncate("hi", 10)
    assert type(result) is str


def test_truncate_special_characters():
    result = truncate("!@#$%^&*()", 4)
    assert result == "!@#$..."


def test_truncate_only_spaces():
    result = truncate("     ", 3)
    assert result == "   ..."


def test_truncate_only_spaces_fits():
    result = truncate("   ", 5)
    assert result == "   "
