"""String algorithms: KMP search, rolling hash, palindrome, anagrams (CF strings ≤2000)."""

from __future__ import annotations

from collections import Counter


def prefix_function(pattern: str) -> list[int]:
    """KMP failure links: pi[i] = length of longest proper prefix of
    pattern[:i+1] that is also a suffix. O(m)."""
    pi = [0] * len(pattern)
    k = 0
    for i in range(1, len(pattern)):
        while k > 0 and pattern[i] != pattern[k]:
            k = pi[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        pi[i] = k
    return pi


def kmp_search(text: str, pattern: str) -> list[int]:
    """All occurrence start indices of pattern in text. O(n+m). Empty pattern -> []."""
    if not pattern or len(pattern) > len(text):
        return []
    pi = prefix_function(pattern)
    hits: list[int] = []
    k = 0
    for i, ch in enumerate(text):
        while k > 0 and ch != pattern[k]:
            k = pi[k - 1]
        if ch == pattern[k]:
            k += 1
        if k == len(pattern):
            hits.append(i - len(pattern) + 1)
            k = pi[k - 1]
    return hits


def rolling_hash_occurrences(text: str, pattern: str) -> list[int]:
    """Rabin-Karp with polynomial rolling hash (mod 2**64 via masking)."""
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []
    mask = (1 << 64) - 1
    base = 9113823
    ph = 0
    th = 0
    for i in range(m):
        ph = (ph * base + ord(pattern[i])) & mask
        th = (th * base + ord(text[i])) & mask
    hits = []
    power = pow(base, m - 1, 1 << 64)
    for i in range(n - m + 1):
        if th == ph and text[i : i + m] == pattern:  # verify on hash hit
            hits.append(i)
        if i < n - m:
            th = ((th - ord(text[i]) * power) * base + ord(text[i + m])) & mask
    return hits


def longest_palindromic_substring(s: str) -> str:
    """Expand-around-center. O(n²) worst, O(1) extra space."""
    if not s:
        return ""
    best = s[0]
    for center in range(len(s)):
        for lo, hi in ((center, center), (center, center + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            cand = s[lo + 1 : hi]
            if len(cand) > len(best):
                best = cand
    return best


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group by sorted-letter signature (Counter key). Order: first-seen groups."""
    groups: dict[tuple[str, ...], list[str]] = {}
    for w in words:
        key = tuple(sorted(Counter(w).items()))
        groups.setdefault(key, []).append(w)
    return list(groups.values())


def is_valid_parentheses(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
