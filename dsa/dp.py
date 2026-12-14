"""Dynamic programming classics with explicit validation."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def fibonacci(n: int) -> int:
    """n-th Fibonacci number (fib(0)=0, fib(1)=1), iterative O(n)/O(1)."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an int")
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def knapsack(values: Sequence[int], weights: Sequence[int], capacity: int) -> int:
    """0/1 knapsack max value. O(n*capacity) time, O(capacity) space."""
    if len(values) != len(weights):
        raise ValueError("values and weights must have the same length")
    if capacity < 0:
        raise ValueError("capacity must be >= 0")
    if any(v < 0 for v in values) or any(w < 0 for w in weights):
        raise ValueError("values and weights must be >= 0")
    dp = [0] * (capacity + 1)
    for v, w in zip(values, weights, strict=True):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def longest_common_subsequence(a: Sequence[T], b: Sequence[T]) -> int:
    """LCS length. O(len(a)*len(b)) time, O(min) space via row rolling."""
    if len(b) > len(a):
        a, b = b, a
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, start=1):
            cur[j] = prev[j - 1] + 1 if x == y else max(prev[j], cur[j - 1])
        prev = cur
    return prev[len(b)]


def two_sum(nums: Sequence[int], target: int) -> tuple[int, int]:
    """Indices (i<j) of two numbers summing to target. O(n) hashmap.
    Raises ValueError if no pair exists (no silent wrong answers)."""
    seen: dict[int, int] = {}
    for j, x in enumerate(nums):
        need = target - x
        if need in seen:
            return seen[need], j
        seen[x] = j
    raise ValueError(f"no pair sums to {target}")
