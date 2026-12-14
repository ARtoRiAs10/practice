"""Backtracking: subsets generation, permutations, N-Queens."""

from __future__ import annotations


def generate_subsets(nums: list[int]) -> list[list[int]]:
    """All subsets via include/exclude backtracking (order: binary-counting)."""
    out: list[list[int]] = []

    def bt(start: int, cur: list[int]) -> None:
        out.append(list(cur))
        for i in range(start, len(nums)):
            cur.append(nums[i])
            bt(i + 1, cur)
            cur.pop()

    bt(0, [])
    return out


def generate_permutations(nums: list[int]) -> list[list[int]]:
    """All permutations (distinct positional permutations)."""
    out: list[list[int]] = []
    used = [False] * len(nums)
    cur: list[int] = []

    def bt() -> None:
        if len(cur) == len(nums):
            out.append(list(cur))
            return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True
                cur.append(x)
                bt()
                cur.pop()
                used[i] = False

    bt()
    return out


def n_queens(n: int) -> list[list[int]]:
    """All solutions to n-queens as column-per-row boards (row -> col lists)."""
    if n < 1:
        raise ValueError("n must be >= 1")
    solutions: list[list[int]] = []
    cols: set[int] = set()
    diag1: set[int] = set()  # r-c constant
    diag2: set[int] = set()  # r+c constant
    board = [-1] * n

    def bt(r: int) -> None:
        if r == n:
            solutions.append(list(board))
            return
        for c in range(n):
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue
            board[r] = c
            cols.add(c)
            diag1.add(r - c)
            diag2.add(r + c)
            bt(r + 1)
            cols.remove(c)
            diag1.remove(r - c)
            diag2.remove(r + c)
            board[r] = -1

    bt(0)
    return solutions
