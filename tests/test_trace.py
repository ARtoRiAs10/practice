"""Trace tests: final snapshot must equal the plain algorithm's result."""

import random

import pytest

from dsa.graphs import bfs, dfs, dijkstra
from dsa.sorting import SORTS
from dsa.trace import (
    trace_bfs,
    trace_binary_search,
    trace_bubble_sort,
    trace_dfs,
    trace_dijkstra,
    trace_insertion_sort,
    trace_knapsack_rows,
    trace_merge_sort,
    trace_quick_sort,
)

TRACERS = {
    "bubble": trace_bubble_sort,
    "insertion": trace_insertion_sort,
    "quick": trace_quick_sort,
    "merge": trace_merge_sort,
}


@pytest.mark.parametrize("name", sorted(TRACERS))
def test_sort_trace_ends_sorted(name):
    rng = random.Random(99)
    data = [rng.randint(0, 100) for _ in range(30)]
    steps = list(TRACERS[name](data))
    assert len(steps) > 1
    assert all(desc for desc, _ in steps)
    assert steps[-1][1] == SORTS[name](data) == sorted(data)
    # every snapshot is a permutation of the input (no loss/duplication)
    for _desc, snap in steps:
        assert sorted(snap) == sorted(data)


def test_binary_search_trace():
    steps = list(trace_binary_search([1, 3, 5, 7, 9], 7))
    assert steps[-1][0] == "found at index 3"
    assert steps[-1][1]["mid"] == 3
    miss = list(trace_binary_search([1, 3, 5], 4))
    assert miss[-1][0] == "not found"


def test_graph_traces_match_plain():
    g = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }
    ug = {k: list(v) for k, v in g.items()}
    assert list(trace_bfs(ug, "A"))[-1][1]["order"] == bfs(ug, "A")
    assert list(trace_dfs(ug, "A"))[-1][1]["order"] == dfs(ug, "A")
    assert list(trace_dijkstra(g, "A"))[-1][1] == dijkstra(g, "A")


def test_knapsack_trace_final_answer():
    steps = list(trace_knapsack_rows([60, 100, 120], [10, 20, 30], 50))
    assert steps[-1][1][-1] == 220
    assert len(steps) == 5  # start + 3 items + answer


def test_trace_snapshots_are_copies():
    steps = list(trace_bubble_sort([3, 1, 2]))
    first_snapshot = steps[0][1]
    first_snapshot.append(999)
    assert steps[-1][1] == [1, 2, 3]  # mutating an old snapshot can't corrupt later ones
