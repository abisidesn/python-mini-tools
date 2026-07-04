"""
test_utils.py — Basic tests for utils.py
Run with: python -m pytest test_utils.py -v
"""
from utils import (
    palindrome_check, celsius_to_fahrenheit, fahrenheit_to_celsius,
    is_prime, primes_up_to, word_count, flatten, days_until
)

def test_palindrome_true():
    assert palindrome_check("racecar") is True
    assert palindrome_check("A man a plan a canal Panama") is True

def test_palindrome_false():
    assert palindrome_check("hello") is False

def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32.0
    assert celsius_to_fahrenheit(100) == 212.0

def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0.0
    assert fahrenheit_to_celsius(212) == 100.0

def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(13) is True
    assert is_prime(1) is False
    assert is_prime(4) is False

def test_primes_up_to():
    assert primes_up_to(10) == [2, 3, 5, 7]

def test_word_count():
    result = word_count("the cat sat on the mat the")
    assert result["the"] == 3
    assert result["cat"] == 1

def test_flatten():
    assert flatten([[1, [2, 3]], [4, [5, [6]]]]) == [1, 2, 3, 4, 5, 6]
    assert flatten([1, 2, 3]) == [1, 2, 3]
