from validators import validate_password
import pytest


# Happy path tests
def test_valid_password_basic():
    result = validate_password("Password1")
    assert result is True


def test_valid_password_long():
    result = validate_password("MySecurePassword123")
    assert result is True


def test_valid_password_with_special_chars():
    result = validate_password("Password1!")
    assert result is True


def test_valid_password_multiple_uppercase():
    result = validate_password("PASSword1")
    assert result is True


def test_valid_password_multiple_digits():
    result = validate_password("Password123")
    assert result is True


def test_valid_password_exactly_8_chars():
    result = validate_password("Passwo1d")
    assert result is True


def test_valid_password_uppercase_at_end():
    result = validate_password("password1A")
    assert result is True


def test_valid_password_digit_at_start():
    result = validate_password("1Password")
    assert result is True


def test_valid_password_with_spaces():
    result = validate_password("Pass 1word")
    assert result is True


# Edge case tests - passwords that fail requirements
def test_password_too_short():
    result = validate_password("Pass1")
    assert result is False


def test_password_too_short_empty_string():
    result = validate_password("")
    assert result is False


def test_password_no_uppercase():
    result = validate_password("password1")
    assert result is False


def test_password_no_digit():
    result = validate_password("Passwordlong")
    assert result is False


def test_password_no_uppercase_no_digit():
    result = validate_password("passwordlong")
    assert result is False


def test_password_exactly_7_chars():
    result = validate_password("Passw1d")
    assert result is False


def test_password_only_uppercase():
    result = validate_password("PASSWORD")
    assert result is False


def test_password_only_digits():
    result = validate_password("12345678")
    assert result is False


def test_password_uppercase_and_short():
    result = validate_password("Pass1")
    assert result is False


def test_password_digit_and_short():
    result = validate_password("pass123")
    assert result is False


def test_password_all_uppercase_no_digit():
    result = validate_password("PASSWORDLONG")
    assert result is False


def test_password_special_chars_only_no_upper_no_digit():
    result = validate_password("!@#$%^&*")
    assert result is False


# pytest.raises tests for TypeError
def test_raises_type_error_for_none():
    with pytest.raises(TypeError):
        validate_password(None)


def test_raises_type_error_for_integer():
    with pytest.raises(TypeError):
        validate_password(12345678)


def test_raises_type_error_for_list():
    with pytest.raises(TypeError):
        validate_password(["Password1"])


def test_raises_type_error_for_dict():
    with pytest.raises(TypeError):
        validate_password({"password": "Password1"})


def test_raises_type_error_for_float():
    with pytest.raises(TypeError):
        validate_password(1.0)


def test_raises_type_error_for_bool():
    with pytest.raises(TypeError):
        validate_password(True)


def test_raises_type_error_for_tuple():
    with pytest.raises(TypeError):
        validate_password(("Password1",))


def test_raises_type_error_for_bytes():
    with pytest.raises(TypeError):
        validate_password(b"Password1")


def test_raises_type_error_message_for_none():
    with pytest.raises(TypeError) as exc_info:
        validate_password(None)
    assert str(exc_info.value) == "Password must be a string"


def test_raises_type_error_message_for_integer():
    with pytest.raises(TypeError) as exc_info:
        validate_password(42)
    assert str(exc_info.value) == "Password must be a string"


def test_raises_type_error_for_zero():
    with pytest.raises(TypeError):
        validate_password(0)


def test_raises_type_error_for_negative_number():
    with pytest.raises(TypeError):
        validate_password(-1)


def test_raises_type_error_for_empty_list():
    with pytest.raises(TypeError):
        validate_password([])
