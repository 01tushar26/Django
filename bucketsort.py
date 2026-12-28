"""Bucket sort implementation.

Run this file directly to see a short demonstration::

    python bucketsort.py
"""

import math

__all__ = [
    "bucket_sort",
    "bucketSort",
    "bucketsort",
]


def _insertion_sort(bucket, reverse=False):
    """Sort ``bucket`` in place using insertion sort and return it.

    Insertion sort keeps bucket sort stable: elements with equal
    values retain their original relative order.
    """
    for i in range(1, len(bucket)):
        current = bucket[i]
        j = i - 1
        if reverse:
            while j >= 0 and bucket[j] < current:
                bucket[j + 1] = bucket[j]
                j -= 1
        else:
            while j >= 0 and bucket[j] > current:
                bucket[j + 1] = bucket[j]
                j -= 1
        bucket[j + 1] = current
    return bucket


def bucket_sort(values, num_buckets=None, reverse=False):
    """Return ``values`` sorted using bucket sort.

    Elements are distributed into ``num_buckets`` buckets according
    to their position in the ``[min(values), max(values)]`` range,
    each bucket is sorted with insertion sort, and the buckets are
    then concatenated in order.

    Sorting is ascending by default; pass ``reverse=True`` for
    descending order. Handles empty and single-element inputs,
    duplicates, negative values, and floats. ``num_buckets``
    defaults to ``len(values)``.

    ``values`` must contain finite numbers. If ``values`` is a list
    it is sorted in place and also returned. Other iterables are
    copied to a list, which is returned sorted.
    """
    if num_buckets is not None:
        if isinstance(num_buckets, bool) or not isinstance(num_buckets, int):
            raise TypeError("num_buckets must be an integer")
        if num_buckets < 1:
            raise ValueError("num_buckets must be at least 1")

    arr = values if isinstance(values, list) else list(values)
    n = len(arr)

    if n < 2:
        return arr

    if num_buckets is None:
        num_buckets = n

    for value in arr:
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("bucket_sort requires finite numbers")

    low = min(arr)
    high = max(arr)
    if low == high:
        return arr

    span = high - low
    all_ints = all(isinstance(value, int) for value in arr)

    buckets = [[] for _ in range(num_buckets)]
    for value in arr:
        if all_ints:
            # Integer arithmetic keeps large ints in the right bucket.
            index = (value - low) * num_buckets // span
        else:
            index = int((value - low) / span * num_buckets)
        if index >= num_buckets:
            index = num_buckets - 1
        buckets[index].append(value)

    result = []
    bucket_order = (
        range(num_buckets - 1, -1, -1) if reverse else range(num_buckets)
    )
    for i in bucket_order:
        result.extend(_insertion_sort(buckets[i], reverse=reverse))

    if arr is values:
        arr[:] = result
        return arr
    return result


# Aliases for convenience / compatibility with common naming styles.
bucketSort = bucket_sort
bucketsort = bucket_sort


def main():
    """Demonstrate bucket sort."""
    data = [64, 25, 12, 22, 11, 90, -3, 0, 25]
    print("Original list:        ", data)
    print("Sorted list (bucket sort):", bucket_sort(list(data)))


if __name__ == "__main__":
    main()
