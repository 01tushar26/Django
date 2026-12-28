"""Selection sort implementation.

Run this file directly to see a short demonstration::

    python selection_sort.py
"""

__all__ = [
    "selection_sort",
    "selectionSort",
    "selectionsort",
]


def selection_sort(values, reverse=False, key=None):
    """Return ``values`` sorted using selection sort.

    On each pass the smallest remaining element (the largest when
    ``reverse=True``) is selected from the unsorted suffix and swapped
    into place, so the prefix up to the current pass is sorted.

    Sorting is ascending by default; pass ``reverse=True`` for
    descending order. Handles empty and single-element inputs,
    duplicates, negative values, and floats. If ``key`` is given it is
    applied to each element once for comparison, like ``sorted``.

    ``values`` must contain mutually comparable items (or keys).
    If ``values`` is a list it is sorted in place and also returned.
    Other iterables are copied to a list, which is returned sorted.

    Note that selection sort is O(n^2) and not stable.
    """
    arr = values if isinstance(values, list) else list(values)
    n = len(arr)

    if n < 2:
        return arr

    keys = [key(value) for value in arr] if key is not None else arr

    for i in range(n - 1):
        target = i
        for j in range(i + 1, n):
            if reverse:
                if keys[j] > keys[target]:
                    target = j
            elif keys[j] < keys[target]:
                target = j
        if target != i:
            arr[i], arr[target] = arr[target], arr[i]
            if keys is not arr:
                keys[i], keys[target] = keys[target], keys[i]

    return arr


# Aliases for convenience / compatibility with common naming styles.
selectionSort = selection_sort
selectionsort = selection_sort


def main():
    """Demonstrate selection sort."""
    data = [64, 25, 12, 22, 11, 90, -3, 0, 25]
    print("Original list:        ", data)
    print("Sorted list (selection sort):", selection_sort(list(data)))


if __name__ == "__main__":
    main()
