from validators import check_confidence_threshold
import pytest


def test_score_meets_threshold_exactly():
    result = check_confidence_threshold(0.5, 0.5)
    assert result is True


def test_score_above_threshold():
    result = check_confidence_threshold(0.8, 0.5)
    assert result is True


def test_score_below_threshold():
    result = check_confidence_threshold(0.3, 0.7)
    assert result is False


def test_score_zero_threshold_zero():
    result = check_confidence_threshold(0.0, 0.0)
    assert result is True


def test_score_one_threshold_one():
    result = check_confidence_threshold(1.0, 1.0)
    assert result is True


def test_score_one_threshold_zero():
    result = check_confidence_threshold(1.0, 0.0)
    assert result is True


def test_score_zero_threshold_one():
    result = check_confidence_threshold(0.0, 1.0)
    assert result is False


def test_score_just_above_threshold():
    result = check_confidence_threshold(0.51, 0.50)
    assert result is True


def test_score_just_below_threshold():
    result = check_confidence_threshold(0.49, 0.50)
    assert result is False


def test_score_high_threshold_not_met():
    result = check_confidence_threshold(0.9, 0.95)
    assert result is False


def test_score_high_threshold_met():
    result = check_confidence_threshold(0.95, 0.95)
    assert result is True


def test_score_zero_threshold_positive():
    result = check_confidence_threshold(0.0, 0.1)
    assert result is False


def test_score_small_above_zero_threshold():
    result = check_confidence_threshold(0.01, 0.0)
    assert result is True


def test_raises_value_error_score_negative():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(-0.1, 0.5)
    assert str(exc_info.value) == "score must be between 0.0 and 1.0"


def test_raises_value_error_score_greater_than_one():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(1.1, 0.5)
    assert str(exc_info.value) == "score must be between 0.0 and 1.0"


def test_raises_value_error_score_large_negative():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(-100.0, 0.5)
    assert str(exc_info.value) == "score must be between 0.0 and 1.0"


def test_raises_value_error_score_large_positive():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(2.0, 0.5)
    assert str(exc_info.value) == "score must be between 0.0 and 1.0"


def test_raises_value_error_threshold_negative():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(0.5, -0.1)
    assert str(exc_info.value) == "threshold must be between 0.0 and 1.0"


def test_raises_value_error_threshold_greater_than_one():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(0.5, 1.1)
    assert str(exc_info.value) == "threshold must be between 0.0 and 1.0"


def test_raises_value_error_threshold_large_negative():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(0.5, -50.0)
    assert str(exc_info.value) == "threshold must be between 0.0 and 1.0"


def test_raises_value_error_threshold_large_positive():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(0.5, 5.0)
    assert str(exc_info.value) == "threshold must be between 0.0 and 1.0"


def test_raises_value_error_score_negative_zero_threshold():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(-0.01, 0.0)
    assert str(exc_info.value) == "score must be between 0.0 and 1.0"


def test_raises_value_error_both_invalid_score_checked_first():
    with pytest.raises(ValueError) as exc_info:
        check_confidence_threshold(-0.5, -0.5)
    assert str(exc_info.value) == "score must be between 0.0 and 1.0"


def test_score_zero_type_float_result():
    result = check_confidence_threshold(0.0, 0.0)
    assert result is True


def test_return_type_is_bool_true():
    result = check_confidence_threshold(0.7, 0.5)
    assert isinstance(result, bool)
    assert result is True


def test_return_type_is_bool_false():
    result = check_confidence_threshold(0.3, 0.5)
    assert isinstance(result, bool)
    assert result is False


def test_score_as_integer_zero():
    result = check_confidence_threshold(0, 0.5)
    assert result is False


def test_score_as_integer_one():
    result = check_confidence_threshold(1, 0.5)
    assert result is True


def test_threshold_as_integer_zero():
    result = check_confidence_threshold(0.5, 0)
    assert result is True


def test_threshold_as_integer_one():
    result = check_confidence_threshold(0.5, 1)
    assert result is False


def test_raises_type_error_score_none():
    with pytest.raises(TypeError):
        check_confidence_threshold(None, 0.5)


def test_raises_type_error_threshold_none():
    with pytest.raises(TypeError):
        check_confidence_threshold(0.5, None)


def test_raises_type_error_score_string():
    with pytest.raises(TypeError):
        check_confidence_threshold("0.5", 0.5)


def test_raises_type_error_threshold_string():
    with pytest.raises(TypeError):
        check_confidence_threshold(0.5, "0.5")


def test_raises_type_error_score_list():
    with pytest.raises(TypeError):
        check_confidence_threshold([0.5], 0.5)


def test_score_very_close_to_threshold_above():
    result = check_confidence_threshold(0.9999999, 0.9999998)
    assert result is True


def test_score_very_close_to_threshold_below():
    result = check_confidence_threshold(0.9999998, 0.9999999)
    assert result is False
