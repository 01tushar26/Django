"""Armstrong (narcissistic) number implementation.

Run this file directly to see a short demonstration::

    python armstrong_number.py

A non-negative integer is an Armstrong number when it equals the sum of
its digits each raised to the power of its digit count, e.g.
``153 = 1**3 + 5**3 + 3**3`` and ``1634 = 1**4 + 6**4 + 3**4 + 8**4``.
Single digits ``0`` through ``9`` therefore count as Armstrong numbers.
"""

__all__ = [
    "is_armstrong_number",
    "is_amstrong_number",
    "is_armstrong",
    "check_armstrong_number",
    "armstrong_numbers_up_to",
    "list_armstrong_numbers",
    "main",
]


def is_armstrong_number(n):
    """Return ``True`` if ``n`` is an Armstrong number, else ``False``.

    The exponent is the number of digits of ``n`` (not a fixed cube).
    Negative integers are not Armstrong numbers and return ``False``.
    ``n`` must be an ``int``; ``bool`` and non-``int`` values raise
    ``TypeError``.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        return False

    digits = []
    remaining = n
    if remaining == 0:
        digits.append(0)
    while remaining > 0:
        digits.append(remaining % 10)
        remaining //= 10

    power = len(digits)
    total = 0
    for digit in digits:
        total += digit**power
        if total > n:
            return False
    return total == n


def armstrong_numbers_up_to(limit):
    """Return all Armstrong numbers from ``0`` up to ``limit`` inclusive.

    ``limit`` must be an ``int``; ``bool`` and non-``int`` values raise
    ``TypeError``. A negative ``limit`` yields an empty list.
    """
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be an integer")
    if limit < 0:
        return []
    return [n for n in range(limit + 1) if is_armstrong_number(n)]


# Aliases for convenience / compatibility with the ticket spelling "amstrong".
is_amstrong_number = is_armstrong_number
is_armstrong = is_armstrong_number
check_armstrong_number = is_armstrong_number
list_armstrong_numbers = armstrong_numbers_up_to


def main():
    """Demonstrate :func:`is_armstrong_number` with sample values."""
    print("Armstrong numbers up to 1000:")
    print(armstrong_numbers_up_to(1000))
    print()
    print("Sample checks:")
    for value in (0, 1, 9, 10, 153, 154, 370, 407, 1634, 9474):
        print(f"{value}: {is_armstrong_number(value)}")


if __name__ == "__main__":
    main()
