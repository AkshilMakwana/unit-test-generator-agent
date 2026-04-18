from data_validator import fiscal_quarter
import pytest


def test_january_returns_q1():
    assert fiscal_quarter(1) == "Q1"


def test_february_returns_q1():
    assert fiscal_quarter(2) == "Q1"


def test_march_returns_q1():
    assert fiscal_quarter(3) == "Q1"


def test_april_returns_q2():
    assert fiscal_quarter(4) == "Q2"


def test_may_returns_q2():
    assert fiscal_quarter(5) == "Q2"


def test_june_returns_q2():
    assert fiscal_quarter(6) == "Q2"


def test_july_returns_q3():
    assert fiscal_quarter(7) == "Q3"


def test_august_returns_q3():
    assert fiscal_quarter(8) == "Q3"


def test_september_returns_q3():
    assert fiscal_quarter(9) == "Q3"


def test_october_returns_q4():
    assert fiscal_quarter(10) == "Q4"


def test_november_returns_q4():
    assert fiscal_quarter(11) == "Q4"


def test_december_returns_q4():
    assert fiscal_quarter(12) == "Q4"


def test_first_month_boundary():
    assert fiscal_quarter(1) == "Q1"


def test_last_month_boundary():
    assert fiscal_quarter(12) == "Q4"


def test_zero_raises_value_error():
    with pytest.raises(ValueError):
        fiscal_quarter(0)


def test_negative_month_raises_value_error():
    with pytest.raises(ValueError):
        fiscal_quarter(-1)


def test_month_thirteen_raises_value_error():
    with pytest.raises(ValueError):
        fiscal_quarter(13)


def test_large_number_raises_value_error():
    with pytest.raises(ValueError):
        fiscal_quarter(100)


def test_very_negative_raises_value_error():
    with pytest.raises(ValueError):
        fiscal_quarter(-12)


def test_value_error_message_for_zero():
    with pytest.raises(ValueError, match="Month must be between 1 and 12, got 0"):
        fiscal_quarter(0)


def test_value_error_message_for_negative():
    with pytest.raises(ValueError, match="Month must be between 1 and 12, got -5"):
        fiscal_quarter(-5)


def test_value_error_message_for_too_large():
    with pytest.raises(ValueError, match="Month must be between 1 and 12, got 13"):
        fiscal_quarter(13)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        fiscal_quarter(None)


def test_string_raises_type_error():
    with pytest.raises(TypeError):
        fiscal_quarter("January")


def test_float_raises_type_error():
    with pytest.raises(TypeError):
        fiscal_quarter(1.5)


def test_empty_list_raises_type_error():
    with pytest.raises(TypeError):
        fiscal_quarter([])


def test_list_raises_type_error():
    with pytest.raises(TypeError):
        fiscal_quarter([1, 2, 3])


def test_return_type_is_string():
    result = fiscal_quarter(1)
    assert isinstance(result, str) == True


def test_q1_format():
    assert fiscal_quarter(1) == "Q1"


def test_q2_format():
    assert fiscal_quarter(4) == "Q2"


def test_q3_format():
    assert fiscal_quarter(7) == "Q3"


def test_q4_format():
    assert fiscal_quarter(10) == "Q4"


def test_quarter_boundary_month_3_to_4():
    assert fiscal_quarter(3) == "Q1"
    assert fiscal_quarter(4) == "Q2"


def test_quarter_boundary_month_6_to_7():
    assert fiscal_quarter(6) == "Q2"
    assert fiscal_quarter(7) == "Q3"


def test_quarter_boundary_month_9_to_10():
    assert fiscal_quarter(9) == "Q3"
    assert fiscal_quarter(10) == "Q4"
