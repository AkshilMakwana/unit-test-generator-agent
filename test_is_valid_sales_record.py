from data_validator import is_valid_sales_record

import pytest


def test_valid_record_returns_true():
    record = {"customer_id": 1, "amount": 100.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_string_customer_id():
    record = {"customer_id": "CUST-001", "amount": 250.0, "date": "2024-06-15"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_integer_amount():
    record = {"customer_id": 42, "amount": 500, "date": "2024-03-10"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_extra_fields():
    record = {"customer_id": 7, "amount": 99.99, "date": "2024-12-31", "notes": "extra"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_zero_amount():
    record = {"customer_id": 1, "amount": 0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_negative_amount():
    record = {"customer_id": 1, "amount": -50.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_float_customer_id():
    record = {"customer_id": 3.14, "amount": 10.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_boolean_amount():
    record = {"customer_id": 1, "amount": True, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_missing_customer_id_returns_false():
    record = {"amount": 100.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is False


def test_missing_amount_returns_false():
    record = {"customer_id": 1, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is False


def test_missing_date_returns_false():
    record = {"customer_id": 1, "amount": 100.0}
    result = is_valid_sales_record(record)
    assert result is False


def test_empty_dict_returns_false():
    record = {}
    result = is_valid_sales_record(record)
    assert result is False


def test_none_customer_id_returns_false():
    record = {"customer_id": None, "amount": 100.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is False


def test_none_amount_returns_false():
    record = {"customer_id": 1, "amount": None, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is False


def test_none_date_returns_false():
    record = {"customer_id": 1, "amount": 100.0, "date": None}
    result = is_valid_sales_record(record)
    assert result is False


def test_all_fields_none_returns_false():
    record = {"customer_id": None, "amount": None, "date": None}
    result = is_valid_sales_record(record)
    assert result is False


def test_only_extra_fields_returns_false():
    record = {"notes": "hello", "region": "north"}
    result = is_valid_sales_record(record)
    assert result is False


def test_missing_two_required_fields_returns_false():
    record = {"customer_id": 1}
    result = is_valid_sales_record(record)
    assert result is False


def test_missing_all_required_fields_returns_false():
    record = {"unrelated_key": "value"}
    result = is_valid_sales_record(record)
    assert result is False


def test_customer_id_none_amount_missing_returns_false():
    record = {"customer_id": None, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is False


def test_valid_record_with_empty_string_date():
    record = {"customer_id": 1, "amount": 100.0, "date": ""}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_empty_string_customer_id():
    record = {"customer_id": "", "amount": 100.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_list_as_amount():
    record = {"customer_id": 1, "amount": [100, 200], "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert result is True


def test_valid_record_with_dict_as_date():
    record = {"customer_id": 1, "amount": 100.0, "date": {"year": 2024}}
    result = is_valid_sales_record(record)
    assert result is True


def test_record_with_none_value_for_all_and_extra_fields_returns_false():
    record = {"customer_id": None, "amount": None, "date": None, "extra": "data"}
    result = is_valid_sales_record(record)
    assert result is False


def test_valid_record_returns_bool_type():
    record = {"customer_id": 1, "amount": 100.0, "date": "2024-01-01"}
    result = is_valid_sales_record(record)
    assert isinstance(result, bool) is True


def test_invalid_record_returns_bool_type():
    record = {}
    result = is_valid_sales_record(record)
    assert isinstance(result, bool) is True
