"""Sorting implementations.

The main implementation in this file is selection sort, as requested
for this ticket. A bubble sort implementation is also provided because
the file is named ``bubblesort.py``.

Run this file directly to see a short demonstration::

    python bubblesort.py
"""

__all__ = [
    "selection_sort",
    "selectionSort",
    "bubble_sort",
    "bubbleSort",
    "bubblesort",
]


def selection_sort(values):
    """Return ``values`` sorted in ascending order using selection sort.

    The algorithm repeatedly finds the smallest remaining element and
    swaps it into the next position of the sorted prefix.

    If ``values`` is a list it is sorted in place and also returned.
    Other iterables are copied to a list, which is returned sorted.
    """
    arr = values if isinstance(values, list) else list(values)
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def bubble_sort(values):
    """Return ``values`` sorted in ascending order using bubble sort.

    Adjacent elements are swapped until a full pass makes no swaps.
    If ``values`` is a list it is sorted in place and also returned.
    Other iterables are copied to a list, which is returned sorted.
    """
    arr = values if isinstance(values, list) else list(values)
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr


# Aliases for convenience / compatibility with common naming styles.
selectionSort = selection_sort
bubbleSort = bubble_sort
bubblesort = bubble_sort


def main():
    """Demonstrate selection sort."""
    data = [64, 25, 12, 22, 11, 90]
    print("Original list:", data)
    print("Sorted list (selection sort):", selection_sort(list(data)))


if __name__ == "__main__":
    main()
