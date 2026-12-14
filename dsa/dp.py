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


def longest_increasing_subsequence(nums: list[int]) -> int:
    """LIS length in O(n log n) via patience sorting (bisect on tails)."""
    import bisect

    tails: list[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def coin_change_min(coins: list[int], amount: int) -> int:
    """Min coins for amount (unbounded), -1 if impossible. O(amount*coins).
    Guaranteed-optimal counterpart to greedy.coin_change_greedy."""
    if amount < 0:
        raise ValueError("amount must be >= 0")
    if any(c <= 0 for c in coins):
        raise ValueError("denominations must be positive")
    INF = amount + 1
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if a >= c:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return -1 if dp[amount] > amount else dp[amount]


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance. O(len(a)*len(b)) time, O(len(b)) space."""
    if len(b) > len(a):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, start=1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb))
        prev = cur
    return prev[len(b)]


def house_robber(nums: list[int]) -> int:
    """Max sum robbing no two adjacent houses. O(n)/O(1)."""
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1
