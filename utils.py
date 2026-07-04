"""
Python Mini Tools - Utility Functions
A collection of handy Python utilities for everyday tasks.
"""

import re
import math
from datetime import datetime


def palindrome_check(text: str) -> bool:
    """Check if a string is a palindrome (ignores spaces & case)."""
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', text).lower()
    return cleaned == cleaned[::-1]


def celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return round((c * 9 / 5) + 32, 2)


def fahrenheit_to_celsius(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return round((f - 32) * 5 / 9, 2)


def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def primes_up_to(limit: int) -> list:
    """Return a list of all primes up to limit using the Sieve of Eratosthenes."""
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(math.sqrt(limit)) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    return [i for i, v in enumerate(sieve) if v]


def word_count(text: str) -> dict:
    """Count the frequency of each word in a string."""
    words = re.findall(r'\b\w+\b', text.lower())
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))


def flatten(nested: list) -> list:
    """Flatten a deeply nested list."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def days_until(date_str: str, fmt: str = "%Y-%m-%d") -> int:
    """Return the number of days until a given date string."""
    target = datetime.strptime(date_str, fmt)
    delta = target - datetime.now()
    return max(0, delta.days)


if __name__ == "__main__":
    print("=== Python Mini Tools Demo ===\n")

    print(f"palindrome_check('racecar') => {palindrome_check('racecar')}")
    print(f"palindrome_check('hello')   => {palindrome_check('hello')}")

    print(f"\n100°C => {celsius_to_fahrenheit(100)}°F")
    print(f"32°F  => {fahrenheit_to_celsius(32)}°C")

    print(f"\nPrimes up to 50: {primes_up_to(50)}")

    sample = "the quick brown fox jumps over the lazy dog the fox"
    print(f"\nWord count (top 3): {dict(list(word_count(sample).items())[:3])}")

    print(f"\nFlatten [[1,[2,3]],[4,[5,[6]]]]: {flatten([[1,[2,3]],[4,[5,[6]]]])}")
