"""Bit manipulation toolkit (CF bitmasks tag)."""

from __future__ import annotations


def single_number(nums: list[int]) -> int:
    """Every element appears twice except one — XOR cancels pairs. O(n)/O(1)."""
    x = 0
    for v in nums:
        x ^= v
    return x


def missing_number(nums: list[int]) -> int:
    """Find the missing number in [0..len] range via XOR. O(n)/O(1)."""
    x = len(nums)
    for i, v in enumerate(nums):
        x ^= i ^ v
    return x


def is_power_of_two(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


def count_bits(n: int) -> int:
    """Number of 1-bits in n (n>=0)."""
    if n < 0:
        raise ValueError("n must be >= 0")
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def swap_bits(n: int, i: int, j: int) -> int:
    if i < 0 or j < 0:
        raise ValueError("bit positions must be >= 0")
    bi, bj = (n >> i) & 1, (n >> j) & 1
    if bi == bj:
        return n
    return n ^ ((1 << i) | (1 << j))


def subsets(nums: list[int]) -> list[list[int]]:
    """All subsets via bitmask enumeration. O(2^n * n)."""
    out = []
    for mask in range(1 << len(nums)):
        out.append([nums[i] for i in range(len(nums)) if mask & (1 << i)])
    return out
