"""Fibonacci numbers, where each number is the sum of the two before it.

The sequence starts with 0, 1, 1, 2, 3, 5, 8, ...

Run directly to print the first numbers::

    python fibbonaci.py        # first 10 numbers
    python fibbonaci.py 20     # first 20 numbers
"""

import argparse


def _validate_count(value, name="count"):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must not be negative")
    return value


def fibonacci_sequence(count):
    """Return the first ``count`` Fibonacci numbers, starting with 0, 1."""
    _validate_count(count)
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def fibonacci(n):
    """Return the nth Fibonacci number (``fibonacci(0) == 0``, ``fibonacci(1) == 1``)."""
    _validate_count(n, name="n")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main():
    parser = argparse.ArgumentParser(description="Print Fibonacci numbers.")
    parser.add_argument(
        "count",
        nargs="?",
        type=int,
        default=10,
        help="how many numbers to print (default: 10)",
    )
    args = parser.parse_args()
    try:
        sequence = fibonacci_sequence(args.count)
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(sequence)


if __name__ == "__main__":
    main()
