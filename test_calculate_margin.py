from data_validator import calculate_margin
import pytest


def test_calculate_margin_typical_values():
    result = calculate_margin(100.0, 60.0)
    assert result == 40.0


def test_calculate_margin_zero_cost():
    result = calculate_margin(200.0, 0.0)
    assert result == 100.0


def test_calculate_margin_high_cost():
    result = calculate_margin(100.0, 99.0)
    assert result == 1.0


def test_calculate_margin_cost_equals_revenue():
    result = calculate_margin(50.0, 50.0)
    assert result == 0.0


def test_calculate_margin_small_values():
    result = calculate_margin(1.0, 0.5)
    assert result == 50.0


def test_calculate_margin_large_values():
    result = calculate_margin(1000000.0, 750000.0)
    assert result == 25.0


def test_calculate_margin_integer_inputs():
    result = calculate_margin(200, 100)
    assert result == 50.0


def test_calculate_margin_fractional_result():
    result = calculate_margin(3.0, 1.0)
    assert result == pytest.approx(66.66666666666667)


def test_calculate_margin_revenue_greater_than_cost():
    result = calculate_margin(500.0, 300.0)
    assert result == 40.0


def test_calculate_margin_cost_just_below_revenue():
    result = calculate_margin(100.0, 99.99)
    assert result == pytest.approx(0.01)


def test_calculate_margin_small_revenue():
    result = calculate_margin(0.01, 0.005)
    assert result == pytest.approx(50.0)


def test_calculate_margin_zero_revenue_raises():
    with pytest.raises(ValueError, match="Revenue must be greater than zero"):
        calculate_margin(0.0, 50.0)


def test_calculate_margin_negative_revenue_raises():
    with pytest.raises(ValueError, match="Revenue must be greater than zero"):
        calculate_margin(-100.0, 50.0)


def test_calculate_margin_negative_revenue_zero_cost_raises():
    with pytest.raises(ValueError, match="Revenue must be greater than zero"):
        calculate_margin(-1.0, 0.0)


def test_calculate_margin_negative_cost_raises():
    with pytest.raises(ValueError, match="Cost cannot be negative"):
        calculate_margin(100.0, -10.0)


def test_calculate_margin_negative_cost_large_value_raises():
    with pytest.raises(ValueError, match="Cost cannot be negative"):
        calculate_margin(500.0, -500.0)


def test_calculate_margin_none_revenue_raises():
    with pytest.raises((TypeError, ValueError)):
        calculate_margin(None, 50.0)


def test_calculate_margin_none_cost_raises():
    with pytest.raises((TypeError, ValueError)):
        calculate_margin(100.0, None)


def test_calculate_margin_string_revenue_raises():
    with pytest.raises((TypeError, ValueError)):
        calculate_margin("100", 50.0)


def test_calculate_margin_string_cost_raises():
    with pytest.raises((TypeError, ValueError)):
        calculate_margin(100.0, "50")


def test_calculate_margin_list_revenue_raises():
    with pytest.raises((TypeError, ValueError)):
        calculate_margin([100.0], 50.0)


def test_calculate_margin_empty_list_revenue_raises():
    with pytest.raises((TypeError, ValueError)):
        calculate_margin([], 50.0)


def test_calculate_margin_zero_revenue_zero_cost_raises():
    with pytest.raises(ValueError, match="Revenue must be greater than zero"):
        calculate_margin(0.0, 0.0)


def test_calculate_margin_negative_both_raises():
    with pytest.raises(ValueError, match="Revenue must be greater than zero"):
        calculate_margin(-50.0, -10.0)


def test_calculate_margin_cost_as_integer_zero():
    result = calculate_margin(100.0, 0)
    assert result == 100.0


def test_calculate_margin_return_type():
    result = calculate_margin(100.0, 40.0)
    assert isinstance(result, float)


def test_calculate_margin_exact_percentage():
    result = calculate_margin(400.0, 100.0)
    assert result == 75.0
