from validators import validate_test_output
import pytest


# Happy path tests

def test_valid_simple_test_function():
    code = """
def test_addition():
    assert 1 + 1 == 2
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_multiple_test_functions():
    code = """
def test_foo():
    assert foo() == 42

def test_bar():
    assert bar() == "hello"
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_test_with_multiple_assertions():
    code = """
def test_something():
    x = 5
    assert x == 5
    assert x > 0
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_test_with_setup():
    code = """
def test_with_setup():
    x = [1, 2, 3]
    assert len(x) == 3
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_code_no_test_functions():
    code = """
x = 1 + 1
print(x)
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_test_with_comments_in_body():
    code = """
def test_commented():
    # This is a comment
    assert 2 + 2 == 4
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_assert_true_in_expression():
    code = """
def test_something():
    assert True == True
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_assert_1_eq_1_as_part_of_expression():
    code = """
def test_something():
    assert (1 == 1) or False
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_test_with_pass_not_only_statement():
    code = """
def test_something():
    assert 1 == 2
    pass
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_indented_test_functions():
    code = """
class TestClass:
    def test_method(self):
        assert 1 + 1 == 2
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_multiline_with_blank_lines():
    code = """
def test_something():

    x = 1

    assert x == 1

"""
    result = validate_test_output(code)
    assert result == True


def test_valid_string_with_assert_true_substring():
    code = """
def test_something():
    assert "assert True" == "assert True"
"""
    result = validate_test_output(code)
    assert result == True


# Edge case tests

def test_assert_true_standalone_returns_false():
    code = "assert True"
    result = validate_test_output(code)
    assert result == False


def test_assert_true_in_test_body_returns_false():
    code = """
def test_weak():
    assert True
"""
    result = validate_test_output(code)
    assert result == False


def test_assert_1_eq_1_standalone_returns_false():
    code = "assert 1 == 1"
    result = validate_test_output(code)
    assert result == False


def test_assert_1_eq_1_in_test_body_returns_false():
    code = """
def test_weak():
    assert 1 == 1
"""
    result = validate_test_output(code)
    assert result == False


def test_pass_only_test_body_returns_false():
    code = """
def test_empty():
    pass
"""
    result = validate_test_output(code)
    assert result == False


def test_pass_only_with_comments_returns_false():
    code = """
def test_only_comments():
    # This is just a comment
    pass
"""
    result = validate_test_output(code)
    assert result == False


def test_pass_only_with_blank_lines_returns_false():
    code = """
def test_blank_lines():

    pass

"""
    result = validate_test_output(code)
    assert result == False


def test_assert_true_with_leading_spaces_returns_false():
    code = "    assert True"
    result = validate_test_output(code)
    assert result == False


def test_assert_1_eq_1_with_leading_spaces_returns_false():
    code = "    assert 1 == 1"
    result = validate_test_output(code)
    assert result == False


def test_single_valid_assertion_line():
    code = "assert 1 == 2"
    result = validate_test_output(code)
    assert result == True


def test_whitespace_only_string_raises_value_error():
    with pytest.raises(ValueError):
        validate_test_output("   ")


def test_newlines_only_raises_value_error():
    with pytest.raises(ValueError):
        validate_test_output("\n\n\n")


def test_tab_only_raises_value_error():
    with pytest.raises(ValueError):
        validate_test_output("\t")


def test_none_raises_value_error():
    with pytest.raises(ValueError):
        validate_test_output(None)


def test_empty_string_raises_value_error():
    with pytest.raises(ValueError):
        validate_test_output("")


def test_none_raises_value_error_with_message():
    with pytest.raises(ValueError, match="test_code cannot be None"):
        validate_test_output(None)


def test_empty_string_raises_value_error_with_message():
    with pytest.raises(ValueError, match="test_code cannot be empty"):
        validate_test_output("")


def test_whitespace_raises_value_error_with_message():
    with pytest.raises(ValueError, match="test_code cannot be empty"):
        validate_test_output("   \n  ")


def test_multiple_test_functions_one_with_pass_returns_false():
    code = """
def test_good():
    assert 1 + 1 == 2

def test_bad():
    pass
"""
    result = validate_test_output(code)
    assert result == False


def test_multiple_test_functions_one_with_assert_true_returns_false():
    code = """
def test_good():
    assert 1 + 1 == 2

def test_bad():
    assert True
"""
    result = validate_test_output(code)
    assert result == False


def test_multiple_test_functions_one_with_assert_1_eq_1_returns_false():
    code = """
def test_good():
    assert 1 + 1 == 2

def test_bad():
    assert 1 == 1
"""
    result = validate_test_output(code)
    assert result == False


def test_assert_true_not_exact_match_returns_true():
    code = """
def test_something():
    assert True or False
"""
    result = validate_test_output(code)
    assert result == True


def test_assert_1_not_exact_1_eq_1_returns_true():
    code = """
def test_something():
    assert 1 == 1 == 1
"""
    result = validate_test_output(code)
    assert result == True


def test_integer_input_processes_as_string():
    result = validate_test_output(123)
    assert result == True


def test_integer_0_raises_value_error():
    with pytest.raises(ValueError):
        validate_test_output(0)


def test_test_function_followed_by_another_function_not_affected():
    code = """
def test_first():
    pass

def helper():
    pass
"""
    result = validate_test_output(code)
    assert result == False


def test_nested_function_not_starting_with_test():
    code = """
def setup():
    pass

def test_real():
    assert 1 + 1 == 2
"""
    result = validate_test_output(code)
    assert result == True


def test_test_function_with_only_comments_and_pass_returns_false():
    code = """
def test_no_logic():
    # comment 1
    # comment 2
    pass
"""
    result = validate_test_output(code)
    assert result == False


def test_assert_true_inline_comment_does_not_match():
    code = """
def test_something():
    result = func()
    assert result == True  # assert True
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_code_with_imports():
    code = """
import os

def test_something():
    assert os.path.sep in ["/", "\\\\"]
"""
    result = validate_test_output(code)
    assert result == True


def test_valid_test_raises_exception():
    code = """
def test_raises():
    with pytest.raises(ValueError):
        int("not_a_number")
"""
    result = validate_test_output(code)
    assert result == True


def test_empty_test_body_all_comments():
    code = """
def test_only_comment():
    # assert something
"""
    result = validate_test_output(code)
    assert result == False


def test_test_function_colon_not_at_end_not_detected():
    code = """
def test_something(): pass
"""
    result = validate_test_output(code)
    assert result == True


def test_single_assert_true_line_not_in_function():
    code = "assert True\nassert 1 + 1 == 2"
    result = validate_test_output(code)
    assert result == False


def test_assert_1_eq_1_line_not_in_function():
    code = "assert 1 == 1\nassert 2 + 2 == 4"
    result = validate_test_output(code)
    assert result == False
