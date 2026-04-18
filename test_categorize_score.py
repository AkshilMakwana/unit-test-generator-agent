from data_validator import categorize_score
import pytest


def test_score_90_returns_A():
    result = categorize_score(90)
    assert result == "A"


def test_score_100_returns_A():
    result = categorize_score(100)
    assert result == "A"


def test_score_95_returns_A():
    result = categorize_score(95)
    assert result == "A"


def test_score_80_returns_B():
    result = categorize_score(80)
    assert result == "B"


def test_score_85_returns_B():
    result = categorize_score(85)
    assert result == "B"


def test_score_89_returns_B():
    result = categorize_score(89)
    assert result == "B"


def test_score_70_returns_C():
    result = categorize_score(70)
    assert result == "C"


def test_score_75_returns_C():
    result = categorize_score(75)
    assert result == "C"


def test_score_79_returns_C():
    result = categorize_score(79)
    assert result == "C"


def test_score_60_returns_D():
    result = categorize_score(60)
    assert result == "D"


def test_score_65_returns_D():
    result = categorize_score(65)
    assert result == "D"


def test_score_69_returns_D():
    result = categorize_score(69)
    assert result == "D"


def test_score_0_returns_F():
    result = categorize_score(0)
    assert result == "F"


def test_score_50_returns_F():
    result = categorize_score(50)
    assert result == "F"


def test_score_59_returns_F():
    result = categorize_score(59)
    assert result == "F"


def test_score_1_returns_F():
    result = categorize_score(1)
    assert result == "F"


def test_score_raises_value_error_for_negative():
    with pytest.raises(ValueError):
        categorize_score(-1)


def test_score_raises_value_error_for_above_100():
    with pytest.raises(ValueError):
        categorize_score(101)


def test_score_raises_value_error_negative_large():
    with pytest.raises(ValueError):
        categorize_score(-100)


def test_score_raises_value_error_large_positive():
    with pytest.raises(ValueError):
        categorize_score(200)


def test_score_raises_value_error_message_negative():
    with pytest.raises(ValueError, match="Score must be between 0 and 100, got -1"):
        categorize_score(-1)


def test_score_raises_value_error_message_above_100():
    with pytest.raises(ValueError, match="Score must be between 0 and 100, got 101"):
        categorize_score(101)


def test_score_raises_type_error_for_none():
    with pytest.raises(TypeError):
        categorize_score(None)


def test_score_raises_type_error_for_string():
    with pytest.raises(TypeError):
        categorize_score("85")


def test_score_raises_type_error_for_list():
    with pytest.raises(TypeError):
        categorize_score([85])


def test_score_raises_type_error_for_float():
    with pytest.raises((TypeError, ValueError)):
        categorize_score(85.5)


def test_score_boundary_exactly_90_is_A():
    result = categorize_score(90)
    assert result == "A"


def test_score_boundary_exactly_80_is_B():
    result = categorize_score(80)
    assert result == "B"


def test_score_boundary_exactly_70_is_C():
    result = categorize_score(70)
    assert result == "C"


def test_score_boundary_exactly_60_is_D():
    result = categorize_score(60)
    assert result == "D"


def test_score_zero_is_F():
    result = categorize_score(0)
    assert result == "F"


def test_score_negative_one_raises_value_error():
    with pytest.raises(ValueError):
        categorize_score(-1)


def test_score_101_raises_value_error():
    with pytest.raises(ValueError):
        categorize_score(101)
