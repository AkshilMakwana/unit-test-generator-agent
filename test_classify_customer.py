from data_validator import classify_customer
import pytest


def test_classify_customer_platinum():
    result = classify_customer(10000.0)
    assert result == "platinum"


def test_classify_customer_platinum_above_threshold():
    result = classify_customer(20000.0)
    assert result == "platinum"


def test_classify_customer_gold():
    result = classify_customer(5000.0)
    assert result == "gold"


def test_classify_customer_gold_mid_range():
    result = classify_customer(7500.0)
    assert result == "gold"


def test_classify_customer_silver():
    result = classify_customer(1000.0)
    assert result == "silver"


def test_classify_customer_silver_mid_range():
    result = classify_customer(3000.0)
    assert result == "silver"


def test_classify_customer_bronze():
    result = classify_customer(500.0)
    assert result == "bronze"


def test_classify_customer_bronze_low_value():
    result = classify_customer(1.0)
    assert result == "bronze"


def test_classify_customer_bronze_just_below_silver():
    result = classify_customer(999.99)
    assert result == "bronze"


def test_classify_customer_silver_just_below_gold():
    result = classify_customer(4999.99)
    assert result == "silver"


def test_classify_customer_gold_just_below_platinum():
    result = classify_customer(9999.99)
    assert result == "gold"


def test_classify_customer_platinum_exact_boundary():
    result = classify_customer(10000.0)
    assert result == "platinum"


def test_classify_customer_gold_exact_boundary():
    result = classify_customer(5000.0)
    assert result == "gold"


def test_classify_customer_silver_exact_boundary():
    result = classify_customer(1000.0)
    assert result == "silver"


def test_classify_customer_zero():
    result = classify_customer(0.0)
    assert result == "bronze"


def test_classify_customer_zero_integer():
    result = classify_customer(0)
    assert result == "bronze"


def test_classify_customer_integer_spend():
    result = classify_customer(5000)
    assert result == "gold"


def test_classify_customer_large_value():
    result = classify_customer(1000000.0)
    assert result == "platinum"


def test_classify_customer_small_fraction():
    result = classify_customer(0.01)
    assert result == "bronze"


def test_classify_customer_negative_raises_value_error():
    with pytest.raises(ValueError):
        classify_customer(-1.0)


def test_classify_customer_negative_large_raises_value_error():
    with pytest.raises(ValueError):
        classify_customer(-10000.0)


def test_classify_customer_negative_small_raises_value_error():
    with pytest.raises(ValueError):
        classify_customer(-0.01)


def test_classify_customer_negative_integer_raises_value_error():
    with pytest.raises(ValueError):
        classify_customer(-500)


def test_classify_customer_negative_error_message():
    with pytest.raises(ValueError, match="Annual spend cannot be negative"):
        classify_customer(-1.0)


def test_classify_customer_wrong_type_string():
    with pytest.raises((TypeError, ValueError)):
        classify_customer("1000")


def test_classify_customer_wrong_type_none():
    with pytest.raises((TypeError, ValueError)):
        classify_customer(None)


def test_classify_customer_wrong_type_list():
    with pytest.raises((TypeError, ValueError)):
        classify_customer([])


def test_classify_customer_return_type_platinum():
    result = classify_customer(15000.0)
    assert isinstance(result, str)
    assert result == "platinum"


def test_classify_customer_return_type_gold():
    result = classify_customer(7000.0)
    assert isinstance(result, str)
    assert result == "gold"


def test_classify_customer_return_type_silver():
    result = classify_customer(2000.0)
    assert isinstance(result, str)
    assert result == "silver"


def test_classify_customer_return_type_bronze():
    result = classify_customer(100.0)
    assert isinstance(result, str)
    assert result == "bronze"
