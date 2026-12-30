#!/usr/bin/env python
"""Check whether a whole number is odd or even.

How to run it:
    python odd.py          # type a whole number when prompted
    python odd.py 42       # pass the whole number as an argument

Examples:
    $ python odd.py 4
    4 is even.
    $ python odd.py 7
    7 is odd.
"""


def is_odd(number):
    """Return True if ``number`` is odd, otherwise False."""
    return number % 2 != 0


def odd_or_even(number):
    """Return ``"odd"`` or ``"even"`` for a whole number.

    Zero is even. Negative whole numbers follow the same rule:
    -3 is odd and -4 is even.
    """
    return "odd" if is_odd(number) else "even"


def main(argv=None):
    """Read a whole number and print whether it is odd or even."""
    import sys

    args = sys.argv[1:] if argv is None else argv

    if args:
        value = args[0]
    else:
        try:
            value = input("Enter a whole number: ")
        except (EOFError, KeyboardInterrupt):
            print("\nPlease enter a whole number.")
            return 1

    try:
        # int() accepts only whole numbers, so text such as "abc"
        # and decimals such as "3.5" are rejected here.
        number = int(str(value).strip())
    except (TypeError, ValueError):
        print(f"{value!r} is not a whole number. Please enter a whole number, e.g. 42, 0 or -3.")
        return 1

    print(f"{number} is {odd_or_even(number)}.")
    return 0


if __name__ == "__main__":
    import sys

    sys.exit(main())
