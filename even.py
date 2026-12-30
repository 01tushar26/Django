"""Tell whether a number entered by the user is even or odd."""


def is_even(number):
    """Return True if *number* is even, False if it is odd."""
    return number % 2 == 0


def main():
    try:
        number = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    if is_even(number):
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


if __name__ == "__main__":
    main()
