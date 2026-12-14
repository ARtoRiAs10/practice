import itertools

import pytest

from dsa.dp import fibonacci, knapsack, longest_common_subsequence, two_sum
from dsa.graphs import bfs, dfs, dijkstra, shortest_path

WEIGHTED = {
    "A": {"B": 1, "C": 4},
    "B": {"A": 1, "C": 2, "D": 5},
    "C": {"A": 4, "B": 2, "D": 1},
    "D": {"B": 5, "C": 1},
}
UNWEIGHTED = {k: list(v) for k, v in WEIGHTED.items()}


def test_bfs_visits_all_in_level_order():
    assert bfs(UNWEIGHTED, "A") == ["A", "B", "C", "D"]


def test_dfs_preorder():
    order = dfs(UNWEIGHTED, "A")
    assert order[0] == "A" and set(order) == set(UNWEIGHTED)


def test_graph_unknown_start_raises():
    with pytest.raises(KeyError):
        bfs(UNWEIGHTED, "Z")
    with pytest.raises(KeyError):
        dijkstra(WEIGHTED, "Z")


def test_dijkstra_distances_and_path():
    assert dijkstra(WEIGHTED, "A") == {"A": 0.0, "B": 1.0, "C": 3.0, "D": 4.0}
    assert shortest_path(WEIGHTED, "A", "D") == ["A", "B", "C", "D"]


def test_dijkstra_rejects_negative_weights():
    with pytest.raises(ValueError):
        dijkstra({"A": {"B": -1}}, "A")


def test_shortest_path_unreachable():
    g = {"A": {"B": 1}, "B": {"A": 1}, "C": {}}
    assert shortest_path(g, "A", "C") == []


@pytest.mark.parametrize("n,expected", [(0, 0), (1, 1), (2, 1), (6, 8), (10, 55), (20, 6765)])
def test_fibonacci_values(n, expected):
    assert fibonacci(n) == expected


@pytest.mark.parametrize("bad", [-1, -100])
def test_fibonacci_rejects_negative(bad):
    with pytest.raises(ValueError):
        fibonacci(bad)


def test_fibonacci_rejects_non_int():
    with pytest.raises(TypeError):
        fibonacci(3.5)  # type: ignore[arg-type]


def test_knapsack_matches_brute_force():
    values = [60, 100, 120, 30]
    weights = [10, 20, 30, 15]
    for capacity in (0, 10, 50, 75, 1000):
        best = 0
        for r in range(len(values) + 1):
            for combo in itertools.combinations(range(len(values)), r):
                if sum(weights[i] for i in combo) <= capacity:
                    best = max(best, sum(values[i] for i in combo))
        assert knapsack(values, weights, capacity) == best


def test_knapsack_validation():
    with pytest.raises(ValueError):
        knapsack([1, 2], [1], 5)
    with pytest.raises(ValueError):
        knapsack([1], [1], -1)
    with pytest.raises(ValueError):
        knapsack([-1], [1], 5)


def test_lcs_known_cases():
    assert longest_common_subsequence("ABCBDAB", "BDCABA") == 4
    assert longest_common_subsequence("", "abc") == 0
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence([1, 2, 3], [2, 3, 4]) == 2


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    with pytest.raises(ValueError):
        two_sum([1, 2, 3], 99)
