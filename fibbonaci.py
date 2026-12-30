"""Fibonacci numbers.

Run this file directly to see the start of the sequence::

    python fibbonaci.py

Pass a count to see that many terms instead::

    python fibbonaci.py 15

The sequence starts with 0 and 1, and each following number is the sum
of the two numbers before it: 0, 1, 1, 2, 3, 5, 8, 13, ...

``fibonacci(n)`` returns the single number at position ``n`` (0-based),
so ``fibonacci(0)`` is ``0`` and ``fibonacci(1)`` is ``1``.
``fibonacci_sequence(count)`` returns the first ``count`` numbers.
Negative positions/counts are rejected with ``ValueError``.
"""

import sys

__all__ = [
    "fibonacci",
    "fibbonaci",
    "fibonacci_sequence",
    "fibbonaci_sequence",
    "fibonacci_generator",
]


def _validate_non_negative_int(value, name):
    """Return ``value`` if it is a non-negative integer, otherwise raise."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    return value


def fibonacci(n):
    """Return the ``n``-th Fibonacci number (0-based), computed iteratively."""
    _validate_non_negative_int(n, "n")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_sequence(count):
    """Return a list of the first ``count`` Fibonacci numbers."""
    _validate_non_negative_int(count, "count")
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def fibonacci_generator():
    """Yield Fibonacci numbers indefinitely, starting at 0, 1, 1, 2, ..."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# Aliases matching the (misspelled) file name, for convenience.
fibbonaci = fibonacci
fibbonaci_sequence = fibonacci_sequence


def main(argv=None):
    """Print the first Fibonacci numbers (10 by default, or ``argv`` count)."""
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) > 1:
        print("Usage: python fibbonaci.py [count]", file=sys.stderr)
        return 2
    count = 10
    if argv:
        try:
            count = _validate_non_negative_int(int(argv[0]), "count")
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
    print(f"First {count} Fibonacci numbers:")
    print(fibonacci_sequence(count))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
