#!/usr/bin/env python
"""Tell whether a whole number entered by the user is even or odd."""


def main():
    """Ask for a whole number and print whether it is even or odd."""
    raw = input("Enter a whole number: ")
    try:
        number = int(raw)
    except ValueError:
        print(f"{raw!r} is not a whole number. Please enter a whole number.")
        return

    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")


if __name__ == "__main__":
    main()
