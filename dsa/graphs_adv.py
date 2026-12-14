"""Advanced graph algorithms: topo sort, MST (Kruskal/Prim), bipartite, components."""

from __future__ import annotations

import heapq
from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

from .trees_adv import DSU

N = TypeVar("N", bound=Hashable)


def topological_sort(graph: Mapping[N, Iterable[N]]) -> list[N]:
    """Kahn's algorithm. Raises ValueError on cycles. O(V+E)."""
    indeg: dict[N, int] = {node: 0 for node in graph}
    for _node, neighbours in graph.items():
        for nb in neighbours:
            indeg[nb] = indeg.get(nb, 0) + 1
    queue: deque[N] = deque([n for n, d in indeg.items() if d == 0])
    order: list[N] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nb in graph.get(node, []):
            indeg[nb] -= 1
            if indeg[nb] == 0:
                queue.append(nb)
    if len(order) != len(indeg):
        raise ValueError("graph has a cycle — no topological order exists")
    return order


def kruskal_mst(
    edges: list[tuple[N, N, float]], n_nodes: int = 0
) -> tuple[float, list[tuple[N, N, float]]]:
    """Minimum spanning forest via Kruskal + DSU. Returns (total, edges).

    `n_nodes` is only used as a fast path guard for int-labelled nodes;
    arbitrary hashable labels are mapped internally either way.
    """
    index: dict[N, int] = {}
    for u, v, _w in edges:
        index.setdefault(u, len(index))
        index.setdefault(v, len(index))
    dsu = DSU(len(index))
    total = 0.0
    chosen: list[tuple[N, N, float]] = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(index[u], index[v]):
            chosen.append((u, v, w))
            total += float(w)
    return total, chosen


def prim_mst(
    graph: Mapping[N, Mapping[N, float]], start: N
) -> tuple[float, list[tuple[N, N, float]]]:
    """Prim's MST from `start` over a weighted adjacency dict."""
    if start not in graph:
        raise KeyError(f"start node {start!r} not in graph")
    visited = {start}
    heap: list[tuple[float, N, N]] = []
    for nb, w in graph[start].items():
        heapq.heappush(heap, (float(w), start, nb))
    total, edges = 0.0, []
    while heap and len(visited) < len(graph):
        w, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        total += w
        edges.append((u, v, w))
        for nb, wt in graph.get(v, {}).items():
            if nb not in visited:
                heapq.heappush(heap, (float(wt), v, nb))
    return total, edges


def is_bipartite(graph: Mapping[N, Iterable[N]]) -> bool:
    """Two-colouring check over all components. O(V+E)."""
    colour: dict[N, int] = {}
    for root in graph:
        if root in colour:
            continue
        colour[root] = 0
        queue: deque[N] = deque([root])
        while queue:
            node = queue.popleft()
            for nb in graph.get(node, []):
                if nb not in colour:
                    colour[nb] = colour[node] ^ 1
                    queue.append(nb)
                elif colour[nb] == colour[node]:
                    return False
    return True


def connected_components(graph: Mapping[N, Iterable[N]]) -> list[list[N]]:
    """All connected components (order: discovery)."""
    seen: set[N] = set()
    out: list[list[N]] = []
    for root in graph:
        if root in seen:
            continue
        comp = []
        stack = [root]
        seen.add(root)
        while stack:
            node = stack.pop()
            comp.append(node)
            for nb in graph.get(node, []):
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        out.append(comp)
    return out
