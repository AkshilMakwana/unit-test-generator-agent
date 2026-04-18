from validators import days_between
import pytest


def test_same_date():
    assert days_between("2023-01-01", "2023-01-01") == 0


def test_one_day_apart():
    assert days_between("2023-01-01", "2023-01-02") == 1


def test_one_day_apart_reversed():
    assert days_between("2023-01-02", "2023-01-01") == 1


def test_one_year_apart():
    assert days_between("2022-01-01", "2023-01-01") == 365


def test_leap_year():
    assert days_between("2020-01-01", "2021-01-01") == 366


def test_across_months():
    assert days_between("2023-01-31", "2023-03-01") == 29


def test_large_gap():
    assert days_between("2000-01-01", "2023-12-31") == 8765


def test_end_of_year_to_start_of_next():
    assert days_between("2022-12-31", "2023-01-01") == 1


def test_february_non_leap():
    assert days_between("2023-02-01", "2023-03-01") == 28


def test_february_leap():
    assert days_between("2020-02-01", "2020-03-01") == 29


def test_date1_later_than_date2():
    assert days_between("2023-12-31", "2023-01-01") == 364


def test_one_week_apart():
    assert days_between("2023-06-01", "2023-06-08") == 7


def test_thirty_days_apart():
    assert days_between("2023-04-01", "2023-05-01") == 30


def test_raises_value_error_for_invalid_date1():
    with pytest.raises(ValueError):
        days_between("not-a-date", "2023-01-01")


def test_raises_value_error_for_invalid_date2():
    with pytest.raises(ValueError):
        days_between("2023-01-01", "not-a-date")


def test_raises_value_error_for_both_invalid():
    with pytest.raises(ValueError):
        days_between("bad-date", "also-bad")


def test_raises_value_error_wrong_format_date1():
    with pytest.raises(ValueError):
        days_between("01-01-2023", "2023-01-01")


def test_raises_value_error_wrong_format_date2():
    with pytest.raises(ValueError):
        days_between("2023-01-01", "01-01-2023")


def test_raises_value_error_empty_string_date1():
    with pytest.raises(ValueError):
        days_between("", "2023-01-01")


def test_raises_value_error_empty_string_date2():
    with pytest.raises(ValueError):
        days_between("2023-01-01", "")


def test_raises_value_error_both_empty():
    with pytest.raises(ValueError):
        days_between("", "")


def test_raises_value_error_date1_wrong_separator():
    with pytest.raises(ValueError):
        days_between("2023/01/01", "2023-01-01")


def test_raises_value_error_date2_wrong_separator():
    with pytest.raises(ValueError):
        days_between("2023-01-01", "2023/01/01")


def test_raises_value_error_date1_partial():
    with pytest.raises(ValueError):
        days_between("2023-01", "2023-01-01")


def test_raises_value_error_date2_partial():
    with pytest.raises(ValueError):
        days_between("2023-01-01", "2023-01")


def test_raises_value_error_invalid_month_date1():
    with pytest.raises(ValueError):
        days_between("2023-13-01", "2023-01-01")


def test_raises_value_error_invalid_day_date2():
    with pytest.raises(ValueError):
        days_between("2023-01-01", "2023-01-32")


def test_raises_value_error_numeric_date1():
    with pytest.raises((ValueError, TypeError)):
        days_between(20230101, "2023-01-01")


def test_raises_value_error_numeric_date2():
    with pytest.raises((ValueError, TypeError)):
        days_between("2023-01-01", 20230101)


def test_raises_value_error_none_date1():
    with pytest.raises((ValueError, TypeError)):
        days_between(None, "2023-01-01")


def test_raises_value_error_none_date2():
    with pytest.raises((ValueError, TypeError)):
        days_between("2023-01-01", None)


def test_error_message_contains_date1_value():
    with pytest.raises(ValueError, match="date1"):
        days_between("bad-date", "2023-01-01")


def test_error_message_contains_date2_value():
    with pytest.raises(ValueError, match="date2"):
        days_between("2023-01-01", "bad-date")
