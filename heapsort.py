"""Heap sort implementation.

Run this file directly to see a short demonstration::

    python heapsort.py
"""

__all__ = [
    "heap_sort",
    "heapSort",
    "heapsort",
]


def _sift_down(arr, heap_size, root, reverse):
    """Restore the heap property below ``root`` within ``arr[:heap_size]``.

    With ``reverse=False`` this maintains a max-heap (largest element at
    the root); with ``reverse=True`` it maintains a min-heap (smallest
    element at the root), which yields descending order when heap sort
    extracts elements to the end of the list.
    """
    while True:
        chosen = root
        left = 2 * root + 1
        right = left + 1

        if left < heap_size:
            if reverse:
                if arr[left] < arr[chosen]:
                    chosen = left
            elif arr[left] > arr[chosen]:
                chosen = left

        if right < heap_size:
            if reverse:
                if arr[right] < arr[chosen]:
                    chosen = right
            elif arr[right] > arr[chosen]:
                chosen = right

        if chosen == root:
            return
        arr[root], arr[chosen] = arr[chosen], arr[root]
        root = chosen


def heap_sort(values, reverse=False):
    """Return ``values`` sorted using heap sort.

    Sorting is ascending by default; pass ``reverse=True`` for
    descending order. Handles empty and single-element inputs,
    duplicates, and negative values.

    If ``values`` is a list it is sorted in place and also returned.
    Other iterables are copied to a list, which is returned sorted.
    """
    arr = values if isinstance(values, list) else list(values)
    n = len(arr)

    if n < 2:
        return arr

    # Build the heap bottom-up, starting from the last parent node.
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, n, i, reverse)

    # Repeatedly move the root (max/min) just past the end of the heap.
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down(arr, end, 0, reverse)

    return arr


# Aliases for convenience / compatibility with common naming styles.
heapSort = heap_sort
heapsort = heap_sort


def main():
    """Demonstrate heap sort."""
    data = [64, 25, 12, 22, 11, 90, -3, 0, 25]
    print("Original list:       ", data)
    print("Sorted list (heap sort):", heap_sort(list(data)))


if __name__ == "__main__":
    main()
