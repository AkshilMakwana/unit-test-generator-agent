from string_utils import count_words

import pytest


def test_single_word():
    assert count_words("hello") == 1


def test_two_words():
    assert count_words("hello world") == 2


def test_multiple_words():
    assert count_words("the quick brown fox") == 4


def test_sentence_with_punctuation():
    assert count_words("Hello, world!") == 2


def test_five_words():
    assert count_words("one two three four five") == 5


def test_sentence_with_leading_spaces():
    assert count_words("   hello world") == 2


def test_sentence_with_trailing_spaces():
    assert count_words("hello world   ") == 2


def test_sentence_with_leading_and_trailing_spaces():
    assert count_words("   hello world   ") == 2


def test_sentence_with_multiple_spaces_between_words():
    assert count_words("hello   world") == 2


def test_single_word_with_spaces():
    assert count_words("   python   ") == 1


def test_empty_string():
    assert count_words("") == 0


def test_string_with_only_spaces():
    assert count_words("   ") == 0


def test_string_with_single_space():
    assert count_words(" ") == 0


def test_none_input():
    assert count_words(None) == 0


def test_newline_only():
    assert count_words("\n") == 0


def test_tab_only():
    assert count_words("\t") == 0


def test_words_separated_by_newlines():
    assert count_words("hello\nworld") == 2


def test_words_separated_by_tabs():
    assert count_words("hello\tworld") == 2


def test_mixed_whitespace():
    assert count_words("hello \t world \n foo") == 3


def test_long_sentence():
    sentence = "word " * 100
    assert count_words(sentence) == 100


def test_single_character_word():
    assert count_words("a") == 1


def test_numbers_as_words():
    assert count_words("1 2 3") == 3


def test_mixed_numbers_and_words():
    assert count_words("there are 3 cats") == 4


def test_hyphenated_word():
    assert count_words("well-known") == 1


def test_three_words():
    assert count_words("foo bar baz") == 3
