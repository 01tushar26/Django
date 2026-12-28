"""Fibonacci implementation.

Run this file directly to see a short demonstration::

    python fibbonaci.py

The sequence is defined by ``F(0) = 0``, ``F(1) = 1`` and
``F(n) = F(n - 1) + F(n - 2)`` for ``n >= 2``.
"""

__all__ = [
    "fibonacci",
    "fibbonaci",
    "fib",
    "fibonacci_sequence",
    "fibbonaci_sequence",
    "fibonacci_generator",
]


def _validate_non_negative_int(value, name):
    """Return ``value`` if it is a non-negative ``int``, else raise."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    return value


def fibonacci(n):
    """Return the ``n``-th Fibonacci number, computed iteratively.

    ``fibonacci(0)`` is ``0`` and ``fibonacci(1)`` is ``1``.
    ``n`` must be a non-negative integer.
    """
    _validate_non_negative_int(n, "n")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_sequence(count):
    """Return a list of the first ``count`` Fibonacci numbers.

    ``fibonacci_sequence(0)`` is ``[]`` and
    ``fibonacci_sequence(7)`` is ``[0, 1, 1, 2, 3, 5, 8]``.
    ``count`` must be a non-negative integer.
    """
    _validate_non_negative_int(count, "count")
    result = []
    a, b = 0, 1
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result


def fibonacci_generator():
    """Yield Fibonacci numbers indefinitely, starting at 0, 1, 1, 2, ..."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# Aliases for convenience / compatibility with the (misspelled) file name.
fibbonaci = fibonacci
fib = fibonacci
fibbonaci_sequence = fibonacci_sequence


def main():
    """Demonstrate the Fibonacci sequence."""
    count = 10
    print(f"First {count} Fibonacci numbers:")
    print(fibonacci_sequence(count))


if __name__ == "__main__":
    main()
