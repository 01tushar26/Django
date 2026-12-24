"""Sorting implementations runnable as a script.

Run with: python bubblesort.py
"""


def selection_sort(numbers):
    """Sort ``numbers`` in place using selection sort and return it.

    Repeatedly finds the smallest remaining element and swaps it into
    place. Handles empty and single-element lists, duplicates, and
    negative values.
    """
    n = len(numbers)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j
        if min_index != i:
            numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    return numbers


def bubble_sort(numbers):
    """Sort ``numbers`` in place using bubble sort and return it.

    Repeatedly swaps adjacent out-of-order elements, stopping early
    once a pass makes no swaps. Handles empty and single-element
    lists, duplicates, and negative values.
    """
    n = len(numbers)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True
        if not swapped:
            break
    return numbers


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11, 9, -3, 0, 25]
    print("Original:      ", data)
    print("Selection sort:", selection_sort(list(data)))
    print("Bubble sort:   ", bubble_sort(list(data)))
