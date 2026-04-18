from string_utils import normalize_column_name

import pytest


def test_basic_column_name():
    assert normalize_column_name("Total Sales $") == "total_sales"


def test_lowercase_conversion():
    assert normalize_column_name("FirstName") == "firstname"


def test_spaces_replaced_with_underscores():
    assert normalize_column_name("first name") == "first_name"


def test_special_characters_stripped():
    assert normalize_column_name("Revenue (USD)") == "revenue_usd"


def test_multiple_spaces():
    assert normalize_column_name("first   last   name") == "first_last_name"


def test_numbers_preserved():
    assert normalize_column_name("Quarter 1 Sales") == "quarter_1_sales"


def test_already_lowercase_no_specials():
    assert normalize_column_name("sales") == "sales"


def test_mixed_case_with_specials():
    assert normalize_column_name("Total_Sales$") == "totalsales"


def test_leading_trailing_spaces():
    assert normalize_column_name("  total sales  ") == "total_sales"


def test_hash_symbol():
    assert normalize_column_name("Order #") == "order"


def test_percent_symbol():
    assert normalize_column_name("Growth %") == "growth"


def test_hyphen_in_name():
    assert normalize_column_name("year-over-year") == "yearoveryear"


def test_column_with_only_special_chars():
    assert normalize_column_name("$$$") == ""


def test_column_with_numbers_only():
    assert normalize_column_name("123") == "123"


def test_column_with_leading_special_chars():
    assert normalize_column_name("$revenue") == "revenue"


def test_column_with_trailing_special_chars():
    assert normalize_column_name("revenue$") == "revenue"


def test_tab_character():
    assert normalize_column_name("first\tlast") == "first_last"


def test_newline_character():
    assert normalize_column_name("first\nlast") == "first_last"


def test_all_uppercase():
    assert normalize_column_name("TOTAL SALES") == "total_sales"


def test_single_word():
    assert normalize_column_name("Sales") == "sales"


def test_empty_string():
    assert normalize_column_name("") == ""


def test_spaces_only():
    assert normalize_column_name("   ") == ""


def test_single_special_char():
    assert normalize_column_name("@") == ""


def test_underscore_in_input():
    assert normalize_column_name("first_name") == "firstname"


def test_mixed_numbers_and_specials():
    assert normalize_column_name("Q1$Revenue") == "q1revenue"


def test_dot_in_name():
    assert normalize_column_name("first.last") == "firstlast"


def test_comma_in_name():
    assert normalize_column_name("last, first") == "last_first"


def test_exclamation_mark():
    assert normalize_column_name("Total Sales!") == "total_sales"


def test_question_mark():
    assert normalize_column_name("Is Active?") == "is_active"


def test_long_column_name():
    assert normalize_column_name("Total Annual Revenue For The Year 2023 (USD)") == "total_annual_revenue_for_the_year_2023_usd"


def test_wrong_type_integer():
    with pytest.raises(AttributeError):
        normalize_column_name(123)


def test_wrong_type_none():
    with pytest.raises(AttributeError):
        normalize_column_name(None)


def test_wrong_type_list():
    with pytest.raises(AttributeError):
        normalize_column_name(["col"])


def test_wrong_type_dict():
    with pytest.raises(AttributeError):
        normalize_column_name({"col": "value"})


def test_wrong_type_float():
    with pytest.raises(AttributeError):
        normalize_column_name(3.14)
