"""Utilities for checking whether a number is a palindrome."""

import re


def _coerce_to_int(value):
    """Return *value* as an int, raising a clear error for invalid input."""
    # bool is a subclass of int, but True/False are not numbers here.
    if isinstance(value, bool):
        raise TypeError("Invalid number: booleans are not accepted; please provide a number.")

    if isinstance(value, int):
        return value

    if isinstance(value, float):
        if value.is_integer():
            return int(value)
        raise ValueError("Invalid number: please provide a whole number.")

    if isinstance(value, str):
        text = value.strip()
        if not text:
            raise ValueError("Invalid number: please provide a number.")
        if re.fullmatch(r"[+-]?\d+", text):
            return int(text)
        raise ValueError("Invalid number: please provide a number.")

    raise TypeError("Invalid number: please provide a number.")


def is_palindrome_number(value):
    """
    Return True if *value* reads the same forwards and backwards.

    Negative numbers (e.g. -121) are not palindromes: the leading minus
    sign has no counterpart at the end.

    Raises TypeError/ValueError for missing or non-number entries.
    """
    number = _coerce_to_int(value)
    if number < 0:
        return False
    text = str(number)
    return text == text[::-1]


# Aliases for convenience / discoverability.
is_palindrome = is_palindrome_number
check_palindrome = is_palindrome_number
