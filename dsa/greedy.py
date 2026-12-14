"""Greedy algorithms: intervals, fractional knapsack, canonical coin change."""

from __future__ import annotations


def activity_selection(starts: list[int], ends: list[int]) -> list[int]:
    """Max-cardinality set of non-overlapping activities. Returns indices
    sorted by finish time (the greedy order). O(n log n)."""
    if len(starts) != len(ends):
        raise ValueError("starts and ends must have the same length")
    order = sorted(range(len(starts)), key=lambda i: ends[i])
    chosen: list[int] = []
    last_end = None
    for i in order:
        if last_end is None or starts[i] >= last_end:
            chosen.append(i)
            last_end = ends[i]
    return chosen


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Merge overlapping [start,end] intervals. O(n log n)."""
    if not intervals:
        return []
    ordered = sorted((list(iv) for iv in intervals), key=lambda iv: iv[0])
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def fractional_knapsack(values: list[int], weights: list[int], capacity: int) -> float:
    """Greedy fractional knapsack (items divisible) — optimal by value density."""
    if len(values) != len(weights):
        raise ValueError("values and weights must have the same length")
    if capacity < 0 or any(w <= 0 for w in weights) or any(v < 0 for v in values):
        raise ValueError("capacity>=0, weights>0, values>=0 required")
    order = sorted(range(len(values)), key=lambda i: values[i] / weights[i], reverse=True)
    total = 0.0
    remaining = capacity
    for i in order:
        if remaining == 0:
            break
        take = min(weights[i], remaining)
        total += values[i] * (take / weights[i])
        remaining -= take
    return total


def coin_change_greedy(amount: int, denominations: list[int]) -> dict[int, int] | None:
    """Greedy coin change (largest-first). NOTE: optimal only for canonical
    coin systems; returns None if greedy gets stuck (use dp.coin_change_min
    for guaranteed optimum on arbitrary denominations)."""
    if amount < 0:
        raise ValueError("amount must be >= 0")
    result: dict[int, int] = {}
    remaining = amount
    for coin in sorted(denominations, reverse=True):
        if coin <= 0:
            continue
        count, remaining = divmod(remaining, coin)
        if count:
            result[coin] = count
    return result if remaining == 0 else None
