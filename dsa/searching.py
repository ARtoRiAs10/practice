"""Linear and binary search over sequences."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def linear_search(items: Sequence[T], target: T) -> int:
    """Index of first occurrence, or -1. O(n)."""
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1


def binary_search(items: Sequence[T], target: T) -> int:
    """Index of target in a SORTED sequence, or -1. O(log n).

    Raises ValueError if adjacent disorder is detected cheaply at the
    boundaries is NOT attempted (full check is O(n)); callers must pass
    sorted input — documented contract, tested behaviour on sorted data.
    """
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
