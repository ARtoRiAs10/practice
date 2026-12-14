"""Graph algorithms over adjacency dicts: {node: {neighbour: weight}} (weighted)
or {node: [neighbours]} (unweighted, weights default 1 via *_weighted variants)."""

from __future__ import annotations

import heapq
from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

N = TypeVar("N", bound=Hashable)


def bfs(graph: Mapping[N, Iterable[N]], start: N) -> list[N]:
    """Breadth-first visit order from `start` (inclusive). O(V+E)."""
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    seen = {start}
    order = [start]
    queue: deque[N] = deque([start])
    while queue:
        node = queue.popleft()
        for nb in graph.get(node, []):
            if nb not in seen:
                seen.add(nb)
                order.append(nb)
                queue.append(nb)
    return order


def dfs(graph: Mapping[N, Iterable[N]], start: N) -> list[N]:
    """Iterative depth-first pre-order (no recursion limits). O(V+E)."""
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    seen: set[N] = set()
    order: list[N] = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for nb in reversed(list(graph.get(node, []))):
            if nb not in seen:
                stack.append(nb)
    return order


def dijkstra(graph: Mapping[N, Mapping[N, float]], start: N) -> dict[N, float]:
    """Shortest paths from `start`. Raises ValueError on negative weights."""
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    dist: dict[N, float] = {start: 0.0}
    pq: list[tuple[float, N]] = [(0.0, start)]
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
    return dist


def shortest_path(graph: Mapping[N, Mapping[N, float]], start: N, goal: N) -> list[N]:
    """Node path start->goal via Dijkstra parents; [] if unreachable."""
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    dist: dict[N, float] = {start: 0.0}
    prev: dict[N, N] = {}
    pq: list[tuple[float, N]] = [(0.0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if node == goal:
            break
        if d > dist.get(node, float("inf")):
            continue
        for nb, w in graph.get(node, {}).items():
            if w < 0:
                raise ValueError("dijkstra does not support negative weights")
            nd = d + float(w)
            if nd < dist.get(nb, float("inf")):
                dist[nb] = nd
                prev[nb] = node
                heapq.heappush(pq, (nd, nb))
    if goal not in dist:
        return []
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return list(reversed(path))
