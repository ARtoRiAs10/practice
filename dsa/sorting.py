"""Comparison sorts. All return a NEW sorted list; inputs are never mutated."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def bubble_sort(items: Sequence[T]) -> list[T]:
    """O(n²) time, O(1) space. Reference/baseline algorithm."""
    out = list(items)
    for end in range(len(out) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if out[i] > out[i + 1]:
                out[i], out[i + 1] = out[i + 1], out[i]
                swapped = True
        if not swapped:
            break
    return out


def insertion_sort(items: Sequence[T]) -> list[T]:
    """O(n²) worst, O(n) on nearly sorted input. O(1) space."""
    out = list(items)
    for i in range(1, len(out)):
        key = out[i]
        j = i - 1
        while j >= 0 and out[j] > key:
            out[j + 1] = out[j]
            j -= 1
        out[j + 1] = key
    return out


def merge_sort(items: Sequence[T]) -> list[T]:
    """O(n log n) time, O(n) space, stable."""
    data = list(items)
    if len(data) <= 1:
        return data
    mid = len(data) // 2
    left, right = merge_sort(data[:mid]), merge_sort(data[mid:])
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(items: Sequence[T]) -> list[T]:
    """O(n log n) avg, O(n²) worst. Pivot = median-of-three (robust on sorted input)."""
    data = list(items)
    if len(data) <= 1:
        return data

    def sort(lo: int, hi: int) -> None:  # hi exclusive
        while hi - lo > 1:
            mid = (lo + hi - 1) // 2
            # median-of-three pivot selection -> data[lo]
            if data[mid] < data[lo]:
                data[lo], data[mid] = data[mid], data[lo]
            if data[hi - 1] < data[lo]:
                data[lo], data[hi - 1] = data[hi - 1], data[lo]
            if data[mid] < data[lo]:
                data[lo], data[mid] = data[mid], data[lo]
            pivot = data[lo]
            i = lo + 1
            for j in range(lo + 1, hi):
                if data[j] < pivot:
                    data[i], data[j] = data[j], data[i]
                    i += 1
            data[lo], data[i - 1] = data[i - 1], data[lo]
            # recurse on the smaller side, loop on the larger (bounded stack)
            if i - 1 - lo < hi - i:
                sort(lo, i - 1)
                lo = i
            else:
                sort(i, hi)
                hi = i - 1

    sort(0, len(data))
    return data


SORTS = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
}
