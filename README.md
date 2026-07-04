# Python Mini Tools 🐍

A collection of handy Python utility functions for everyday tasks.

## Features

| Function | Description |
|---|---|
| `palindrome_check(text)` | Check if a string is a palindrome |
| `celsius_to_fahrenheit(c)` | Convert °C to °F |
| `fahrenheit_to_celsius(f)` | Convert °F to °C |
| `is_prime(n)` | Check if a number is prime |
| `primes_up_to(limit)` | Sieve of Eratosthenes |
| `word_count(text)` | Frequency map of words |
| `flatten(nested)` | Flatten any nested list |
| `days_until(date_str)` | Days remaining until a date |

## Usage

```python
from utils import palindrome_check, celsius_to_fahrenheit, primes_up_to

print(palindrome_check("racecar"))    # True
print(celsius_to_fahrenheit(100))     # 212.0
print(primes_up_to(20))              # [2, 3, 5, 7, 11, 13, 17, 19]
```

## Run Demo

```bash
python utils.py
```

## License

MIT
