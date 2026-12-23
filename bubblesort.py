"""Bubble sort implementation.

Run directly to see a demonstration::

    python bubblesort.py
"""


def bubble_sort(numbers):
    """Sort a list in place using bubble sort and return it.

    Repeatedly steps through the list, swapping adjacent elements
    that are out of order. Stops early once a full pass makes no
    swaps, meaning the list is already sorted.
    """
    n = len(numbers)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True
        if not swapped:
            break
    return numbers


# Alias matching the module name.
bubblesort = bubble_sort

if __name__ == "__main__":
    example = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original: {example}")
    print(f"Sorted:   {bubble_sort(example.copy())}")
