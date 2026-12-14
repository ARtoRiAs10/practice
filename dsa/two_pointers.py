"""Two-pointer & sliding-window patterns (CF ≤1600 staple techniques)."""

from __future__ import annotations

from collections import Counter, deque


def two_pointer_pair(sorted_nums: list[int], target: int) -> tuple[int, int] | None:
    """Pair summing to target in a SORTED list. O(n). None if absent."""
    lo, hi = 0, len(sorted_nums) - 1
    while lo < hi:
        s = sorted_nums[lo] + sorted_nums[hi]
        if s == target:
            return lo, hi
        if s < target:
            lo += 1
        else:
            hi -= 1
    return None


def three_sum(nums: list[int]) -> list[list[int]]:
    """All unique triplets summing to 0. O(n²) sort + two pointers."""
    arr = sorted(nums)
    out: list[list[int]] = []
    for i in range(len(arr) - 2):
        if i > 0 and arr[i] == arr[i - 1]:
            continue
        lo, hi = i + 1, len(arr) - 1
        while lo < hi:
            s = arr[i] + arr[lo] + arr[hi]
            if s == 0:
                out.append([arr[i], arr[lo], arr[hi]])
                lo += 1
                hi -= 1
                while lo < hi and arr[lo] == arr[lo - 1]:
                    lo += 1
                while lo < hi and arr[hi] == arr[hi + 1]:
                    hi -= 1
            elif s < 0:
                lo += 1
            else:
                hi -= 1
    return out


def container_with_most_water(height: list[int]) -> int:
    """Max water container by two pointers. O(n)."""
    lo, hi, best = 0, len(height) - 1, 0
    while lo < hi:
        best = max(best, min(height[lo], height[hi]) * (hi - lo))
        if height[lo] < height[hi]:
            lo += 1
        else:
            hi -= 1
    return best


def min_window_substring(s: str, t: str) -> str:
    """Smallest substring of s containing all chars of t (multiplicities). O(|s|+|t|)."""
    if not t or len(t) > len(s):
        return ""
    need = Counter(t)
    missing = len(t)
    window: Counter[str] = Counter()
    lo = 0
    best = (len(s) + 1, 0, 0)
    for hi, ch in enumerate(s):
        if need[ch] > 0:
            window[ch] += 1
            if window[ch] <= need[ch]:
                missing -= 1
        while missing == 0:
            if hi - lo + 1 < best[0]:
                best = (hi - lo + 1, lo, hi + 1)
            outgoing = s[lo]
            if need[outgoing] > 0:
                window[outgoing] -= 1
                if window[outgoing] < need[outgoing]:
                    missing += 1
            lo += 1
    return "" if best[0] > len(s) else s[best[1] : best[2]]


def trap_rain_water(height: list[int]) -> int:
    """Trapping rain water. O(n) two pointers with running maxima."""
    lo, hi = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while lo < hi:
        if height[lo] < height[hi]:
            left_max = max(left_max, height[lo])
            water += left_max - height[lo]
            lo += 1
        else:
            right_max = max(right_max, height[hi])
            water += right_max - height[hi]
            hi -= 1
    return water


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    """Maximum of every length-k window via monotonic deque. O(n)."""
    if k < 1 or k > len(nums):
        raise ValueError("k must satisfy 1 <= k <= len(nums)")
    dq: deque[int] = deque()
    out: list[int] = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out
