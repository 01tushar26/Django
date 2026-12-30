"""Heap sort helper.

Provides a standalone heap sort that returns a new list sorted from
smallest to largest without mutating the input list.
"""


def _sift_down(heap, start, end):
    """Restore the max-heap property below ``start`` within ``heap[:end]``."""
    root = start
    while True:
        left = 2 * root + 1
        right = left + 1
        largest = root

        if left < end and heap[left] > heap[largest]:
            largest = left
        if right < end and heap[right] > heap[largest]:
            largest = right

        if largest == root:
            break

        heap[root], heap[largest] = heap[largest], heap[root]
        root = largest


def heap_sort(items):
    """Return a new list containing ``items`` sorted smallest to largest.

    Uses heap sort: the items are arranged into a max-heap, then the
    largest remaining item is repeatedly moved to the end of the list.

    The input is not mutated, and any iterable of comparable items
    (numbers, strings, ...) is accepted. Empty and single-item inputs
    are handled naturally by the algorithm.
    """
    heap = list(items)
    length = len(heap)

    if length < 2:
        return heap

    # Build a max-heap (parents are >= their children).
    for parent in range(length // 2 - 1, -1, -1):
        _sift_down(heap, parent, length)

    # Repeatedly move the largest remaining item (the heap root) to the
    # end of the sorted portion, then restore the heap on the rest.
    for end in range(length - 1, 0, -1):
        heap[0], heap[end] = heap[end], heap[0]
        _sift_down(heap, 0, end)

    return heap
