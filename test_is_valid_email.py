from string_utils import is_valid_email

import pytest


def test_valid_simple_email():
    assert is_valid_email("user@example.com") == True


def test_valid_email_with_subdomain():
    assert is_valid_email("user@mail.example.com") == True


def test_valid_email_with_plus():
    assert is_valid_email("user+tag@example.com") == True


def test_valid_email_with_numbers():
    assert is_valid_email("user123@domain456.org") == True


def test_valid_email_with_dots_in_local():
    assert is_valid_email("first.last@example.com") == True


def test_valid_email_short_domain():
    assert is_valid_email("a@b.co") == True


def test_valid_email_hyphen_in_domain():
    assert is_valid_email("user@my-domain.com") == True


def test_empty_string_returns_false():
    assert is_valid_email("") == False


def test_no_at_sign_returns_false():
    assert is_valid_email("userexample.com") == False


def test_at_sign_at_start_returns_false():
    assert is_valid_email("@example.com") == False


def test_no_dot_in_domain_returns_false():
    assert is_valid_email("user@examplecom") == False


def test_at_sign_at_end_returns_false():
    assert is_valid_email("user@") == False


def test_dot_immediately_after_at_short_domain_returns_false():
    assert is_valid_email("user@.c") == False


def test_domain_only_dot_returns_false():
    assert is_valid_email("user@.") == False


def test_multiple_at_signs_first_local_empty_returns_false():
    assert is_valid_email("@user@example.com") == False


def test_only_at_sign_returns_false():
    assert is_valid_email("@") == False


def test_only_dot_returns_false():
    assert is_valid_email(".") == False


def test_whitespace_only_returns_false():
    assert is_valid_email("   ") == False


def test_at_sign_with_no_domain_dot_returns_false():
    assert is_valid_email("user@a") == False


def test_domain_with_dot_but_too_short_returns_false():
    assert is_valid_email("user@.a") == False


def test_none_returns_false():
    assert is_valid_email(None) == False


def test_domain_exactly_two_chars_no_dot_returns_false():
    assert is_valid_email("user@ab") == False


def test_valid_email_long_tld():
    assert is_valid_email("user@example.museum") == True


def test_valid_email_numeric_tld():
    assert is_valid_email("user@123.456") == True


def test_at_sign_position_one_valid():
    assert is_valid_email("a@b.cd") == True


def test_multiple_dots_in_domain():
    assert is_valid_email("user@a.b.c.d") == True


def test_domain_dot_at_end():
    assert is_valid_email("user@example.") == False


def test_local_part_only_at_sign_no_domain():
    assert is_valid_email("user@") == False
