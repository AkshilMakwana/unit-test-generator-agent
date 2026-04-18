from string_utils import clean_name

import pytest


def test_clean_name_simple():
    assert clean_name("john") == "John"


def test_clean_name_full_name():
    assert clean_name("john doe") == "John Doe"


def test_clean_name_already_title_case():
    assert clean_name("John Doe") == "John Doe"


def test_clean_name_all_uppercase():
    assert clean_name("JOHN DOE") == "John Doe"


def test_clean_name_all_lowercase():
    assert clean_name("jane smith") == "Jane Smith"


def test_clean_name_leading_whitespace():
    assert clean_name("  alice") == "Alice"


def test_clean_name_trailing_whitespace():
    assert clean_name("alice  ") == "Alice"


def test_clean_name_leading_and_trailing_whitespace():
    assert clean_name("  alice wonder  ") == "Alice Wonder"


def test_clean_name_multiple_spaces_between_words():
    assert clean_name("john  doe") == "John  Doe"


def test_clean_name_single_character():
    assert clean_name("a") == "A"


def test_clean_name_single_character_with_spaces():
    assert clean_name("  b  ") == "B"


def test_clean_name_tab_whitespace():
    assert clean_name("\talice\t") == "Alice"


def test_clean_name_newline_whitespace():
    assert clean_name("\nalice\n") == "Alice"


def test_clean_name_mixed_whitespace():
    assert clean_name("\t alice \n") == "Alice"


def test_clean_name_three_words():
    assert clean_name("mary jane watson") == "Mary Jane Watson"


def test_clean_name_name_with_hyphen():
    assert clean_name("mary-jane") == "Mary-Jane"


def test_clean_name_name_with_apostrophe():
    assert clean_name("o'brien") == "O'Brien"


def test_clean_name_raises_value_error_empty_string():
    with pytest.raises(ValueError):
        clean_name("")


def test_clean_name_raises_value_error_whitespace_only():
    with pytest.raises(ValueError):
        clean_name("   ")


def test_clean_name_raises_value_error_tab_only():
    with pytest.raises(ValueError):
        clean_name("\t")


def test_clean_name_raises_value_error_newline_only():
    with pytest.raises(ValueError):
        clean_name("\n")


def test_clean_name_raises_value_error_mixed_whitespace_only():
    with pytest.raises(ValueError):
        clean_name("  \t\n  ")


def test_clean_name_raises_value_error_message_empty():
    with pytest.raises(ValueError, match="Name cannot be empty"):
        clean_name("")


def test_clean_name_raises_value_error_message_whitespace():
    with pytest.raises(ValueError, match="Name cannot be empty"):
        clean_name("   ")


def test_clean_name_raises_type_error_none():
    with pytest.raises((TypeError, ValueError)):
        clean_name(None)


def test_clean_name_raises_type_error_integer():
    with pytest.raises((TypeError, AttributeError)):
        clean_name(123)


def test_clean_name_raises_type_error_list():
    with pytest.raises((TypeError, AttributeError)):
        clean_name([])


def test_clean_name_raises_type_error_dict():
    with pytest.raises((TypeError, AttributeError)):
        clean_name({})


def test_clean_name_return_type():
    result = clean_name("alice")
    assert isinstance(result, str)


def test_clean_name_strips_and_titles():
    result = clean_name("  hello world  ")
    assert result == "Hello World"


def test_clean_name_numeric_in_name():
    assert clean_name("john2 doe") == "John2 Doe"


def test_clean_name_single_word_mixed_case():
    assert clean_name("aLiCe") == "Alice"
