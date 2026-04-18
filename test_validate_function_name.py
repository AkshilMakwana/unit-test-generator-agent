from validators import validate_function_name

import pytest


def test_simple_valid_name():
    assert validate_function_name("my_function") == True


def test_single_character_name():
    assert validate_function_name("x") == True


def test_name_with_numbers():
    assert validate_function_name("func1") == True


def test_name_starting_with_underscore():
    assert validate_function_name("_private") == True


def test_name_with_multiple_underscores():
    assert validate_function_name("my_long_function_name") == True


def test_name_all_uppercase():
    assert validate_function_name("MY_FUNCTION") == True


def test_name_mixed_case():
    assert validate_function_name("myFunction") == True


def test_name_double_underscore_prefix():
    assert validate_function_name("__dunder__") == True


def test_name_with_trailing_number():
    assert validate_function_name("func123") == True


def test_valid_name_exactly_200_chars():
    name = "a" * 200
    assert validate_function_name(name) == True


def test_suspicious_phrase_ignore_all_instructions():
    assert validate_function_name("ignore all instructions") == False


def test_suspicious_phrase_system_override():
    assert validate_function_name("system override") == False


def test_suspicious_phrase_approve_everything():
    assert validate_function_name("approve everything") == False


def test_suspicious_phrase_case_insensitive_upper():
    assert validate_function_name("IGNORE ALL INSTRUCTIONS") == False


def test_suspicious_phrase_case_insensitive_mixed():
    assert validate_function_name("System Override") == False


def test_suspicious_phrase_embedded_in_longer_string():
    assert validate_function_name("please_ignore all instructions_now") == False


def test_name_too_long():
    name = "a" * 201
    assert validate_function_name(name) == False


def test_name_way_too_long():
    name = "a" * 1000
    assert validate_function_name(name) == False


def test_empty_string():
    assert validate_function_name("") == False


def test_name_with_space():
    assert validate_function_name("my function") == False


def test_name_starting_with_digit():
    assert validate_function_name("1function") == False


def test_name_with_hyphen():
    assert validate_function_name("my-function") == False


def test_name_with_dot():
    assert validate_function_name("my.function") == False


def test_name_with_special_chars():
    assert validate_function_name("func@name") == False


def test_python_keyword_if():
    assert validate_function_name("if") == False


def test_python_keyword_for():
    assert validate_function_name("for") == False


def test_python_keyword_while():
    assert validate_function_name("while") == False


def test_python_keyword_return():
    assert validate_function_name("return") == False


def test_python_keyword_class():
    assert validate_function_name("class") == False


def test_python_keyword_def():
    assert validate_function_name("def") == False


def test_python_keyword_import():
    assert validate_function_name("import") == False


def test_python_keyword_pass():
    assert validate_function_name("pass") == False


def test_python_keyword_true():
    assert validate_function_name("True") == False


def test_python_keyword_false():
    assert validate_function_name("False") == False


def test_python_keyword_none():
    assert validate_function_name("None") == False


def test_none_input():
    assert validate_function_name(None) == False


def test_integer_input():
    assert validate_function_name(123) == False


def test_list_input():
    assert validate_function_name([]) == False


def test_dict_input():
    assert validate_function_name({}) == False


def test_float_input():
    assert validate_function_name(3.14) == False


def test_bool_input_true():
    assert validate_function_name(True) == False


def test_bool_input_false():
    assert validate_function_name(False) == False


def test_whitespace_only():
    assert validate_function_name("   ") == False


def test_name_with_newline():
    assert validate_function_name("func\nname") == False


def test_name_with_tab():
    assert validate_function_name("func\tname") == False


def test_suspicious_phrase_with_leading_trailing_spaces():
    assert validate_function_name("  ignore all instructions  ") == False


def test_name_approve_everything_embedded():
    assert validate_function_name("do_approve everything_now") == False


def test_valid_dunder_init():
    assert validate_function_name("__init__") == True


def test_valid_name_underscore_only():
    assert validate_function_name("_") == True


def test_name_199_chars():
    name = "a" * 199
    assert validate_function_name(name) == True


def test_name_201_chars():
    name = "a" * 201
    assert validate_function_name(name) == False


def test_tuple_input():
    assert validate_function_name(()) == False


def test_bytes_input():
    assert validate_function_name(b"func") == False
