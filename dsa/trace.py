"""Step-by-step execution traces for visualization (playground / teaching).

Each trace_* generator yields (description, snapshot) pairs: snapshot is a
copy of the evolving state (list for sorts, dict for search/graphs/dp), so
callers can render every intermediate step — not just the final output.
The final snapshot always equals the plain algorithm's result (tested).
"""

from __future__ import annotations

import heapq
from collections import deque
from collections.abc import Hashable, Iterable, Mapping, Sequence
from typing import TypeVar

T = TypeVar("T")
N = TypeVar("N", bound=Hashable)


def trace_bubble_sort(items: Sequence[T]):
    out = list(items)
    yield f"start: {out}", list(out)
    for end in range(len(out) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if out[i] > out[i + 1]:
                out[i], out[i + 1] = out[i + 1], out[i]
                swapped = True
                yield f"swap positions {i},{i + 1}: {out}", list(out)
        if not swapped:
            break
    yield f"sorted: {out}", list(out)


def trace_insertion_sort(items: Sequence[T]):
    out = list(items)
    yield f"start: {out}", list(out)
    for i in range(1, len(out)):
        key = out[i]
        j = i - 1
        while j >= 0 and out[j] > key:
            out[j + 1] = out[j]
            j -= 1
        out[j + 1] = key
        yield f"insert {key} at index {j + 1}: {out}", list(out)
    yield f"sorted: {out}", list(out)


def trace_quick_sort(items: Sequence[T]):
    out = list(items)
    yield f"start: {out}", list(out)

    def sort(lo: int, hi: int):
        if hi - lo <= 1:
            return
        pivot = out[lo]
        i = lo + 1
        for j in range(lo + 1, hi):
            if out[j] < pivot:
                out[i], out[j] = out[j], out[i]
                i += 1
                yield f"partition around pivot {pivot}: {out}", list(out)
        out[lo], out[i - 1] = out[i - 1], out[lo]
        yield f"pivot {pivot} placed at {i - 1}: {out}", list(out)
        yield from sort(lo, i - 1)
        yield from sort(i, hi)

    yield from sort(0, len(out))
    yield f"sorted: {out}", list(out)


def trace_merge_sort(items: Sequence[T]):
    out = list(items)
    yield f"start: {out}", list(out)

    def msort(lo: int, hi: int):
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        yield from msort(lo, mid)
        yield from msort(mid, hi)
        merged = []
        i, j = lo, mid
        left, right = out[lo:mid], out[mid:hi]
        while i < mid and j < hi:
            if left[i - lo] <= right[j - mid]:
                merged.append(left[i - lo])
                i += 1
            else:
                merged.append(right[j - mid])
                j += 1
        merged.extend(left[i - lo :])
        merged.extend(right[j - mid :])
        out[lo:hi] = merged
        yield f"merged [{lo}:{hi}] -> {merged} (full: {out})", list(out)

    yield from msort(0, len(out))
    yield f"sorted: {out}", list(out)


def trace_binary_search(items: Sequence[T], target: T):
    lo, hi = 0, len(items) - 1
    yield (
        f"search {target} in [{lo}..{hi}]",
        {"lo": lo, "hi": hi, "mid": None, "items": list(items)},
    )
    while lo <= hi:
        mid = (lo + hi) // 2
        yield (
            f"mid={mid} value={items[mid]} vs target={target}",
            {"lo": lo, "hi": hi, "mid": mid, "items": list(items)},
        )
        if items[mid] == target:
            yield (f"found at index {mid}", {"lo": lo, "hi": hi, "mid": mid, "items": list(items)})
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    yield ("not found", {"lo": lo, "hi": hi, "mid": None, "items": list(items)})
    return -1


def trace_bfs(graph: Mapping[N, Iterable[N]], start: N):
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    seen = {start}
    queue = deque([start])
    order: list[N] = []
    yield (
        f"queue=[{start}]",
        {"order": list(order), "queue": list(queue), "seen": sorted(seen, key=str)},
    )
    while queue:
        node = queue.popleft()
        order.append(node)
        for nb in graph.get(node, []):
            if nb not in seen:
                seen.add(nb)
                queue.append(nb)
        yield (
            f"visited {node}; queue={list(queue)}",
            {"order": list(order), "queue": list(queue), "seen": sorted(seen, key=str)},
        )


def trace_dfs(graph: Mapping[N, Iterable[N]], start: N):
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    seen: set[N] = set()
    order: list[N] = []
    stack = [start]
    yield (f"stack=[{start}]", {"order": list(order), "stack": list(stack)})
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for nb in reversed(list(graph.get(node, []))):
            if nb not in seen:
                stack.append(nb)
        yield (f"visited {node}; stack={list(stack)}", {"order": list(order), "stack": list(stack)})


def trace_dijkstra(graph: Mapping[N, Mapping[N, float]], start: N):
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    dist: dict[N, float] = {start: 0.0}
    pq: list[tuple[float, N]] = [(0.0, start)]
    yield (f"dist={dist}", dict(dist))
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist.get(node, float("inf")):
            continue
        for nb, w in graph.get(node, {}).items():
            if w < 0:
                raise ValueError("dijkstra does not support negative weights")
            nd = d + float(w)
            if nd < dist.get(nb, float("inf")):
                dist[nb] = nd
                heapq.heappush(pq, (nd, nb))
                yield (f"via {node}: dist[{nb}]={nd} ({dist})", dict(dist))


def trace_knapsack_rows(values: list[int], weights: list[int], capacity: int):
    """DP table snapshot after each item (the 1-D rolling row)."""
    if len(values) != len(weights):
        raise ValueError("values and weights must have the same length")
    dp = [0] * (capacity + 1)
    yield (f"start capacity={capacity}: dp={dp}", list(dp))
    for idx, (v, w) in enumerate(zip(values, weights, strict=True)):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
        yield (f"after item {idx} (v={v}, w={w}): dp={dp}", list(dp))
    yield (f"answer dp[{capacity}]={dp[capacity]}", list(dp))
