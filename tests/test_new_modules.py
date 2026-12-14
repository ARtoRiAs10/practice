"""Correctness tests for the expansion modules (strings/maths/bits/greedy/
backtracking/two-pointers/advanced trees+graphs/dp/structures)."""

import itertools
import random

import pytest

from dsa.backtracking import generate_permutations, generate_subsets, n_queens
from dsa.bits import count_bits, is_power_of_two, missing_number, single_number, subsets, swap_bits
from dsa.dp import coin_change_min, edit_distance, house_robber, longest_increasing_subsequence
from dsa.graphs_adv import (
    connected_components,
    is_bipartite,
    kruskal_mst,
    prim_mst,
    topological_sort,
)
from dsa.greedy import activity_selection, coin_change_greedy, fractional_knapsack, merge_intervals
from dsa.maths import (
    binomial,
    divisors,
    extended_gcd,
    gcd,
    mod_pow,
    prime_factorization,
    sieve_primes,
)
from dsa.strings import (
    group_anagrams,
    is_valid_parentheses,
    kmp_search,
    longest_palindromic_substring,
    rolling_hash_occurrences,
)
from dsa.structures import has_cycle, kth_largest, reverse_linked_list, top_k_frequent
from dsa.trees_adv import DSU, FenwickTree, SegmentTree, Trie
from dsa.two_pointers import (
    container_with_most_water,
    min_window_substring,
    sliding_window_maximum,
    three_sum,
    trap_rain_water,
    two_pointer_pair,
)


def _brute_find(text, pat):
    return [i for i in range(len(text) - len(pat) + 1) if text[i : i + len(pat)] == pat]


@pytest.mark.parametrize(
    "text,pat",
    [
        ("ababcabcababa", "aba"),
        ("aaaaa", "aa"),
        ("abc", "d"),
        ("", "a"),
        ("abc", ""),
    ],
)
def test_kmp_and_rolling_match_brute_force(text, pat):
    expected = [] if not pat else _brute_find(text, pat)  # empty pattern -> [] by contract
    assert kmp_search(text, pat) == expected
    assert rolling_hash_occurrences(text, pat) == expected


def test_longest_palindromic():
    assert longest_palindromic_substring("babad") in ("bab", "aba")
    assert longest_palindromic_substring("cbbd") == "bb"
    assert longest_palindromic_substring("") == ""
    for s in ("racecar", "abacaba", "xyz"):
        got = longest_palindromic_substring(s)
        assert got == got[::-1] and got in s


def test_group_anagrams_and_parens():
    groups = {tuple(sorted(g)) for g in group_anagrams(["eat", "tea", "tan", "ate"])}
    assert groups == {("ate", "eat", "tea"), ("tan",)}
    assert is_valid_parentheses("([{}])")
    assert not is_valid_parentheses("([)]")
    assert not is_valid_parentheses("(")


def test_maths():
    assert sieve_primes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert prime_factorization(360) == {2: 3, 3: 2, 5: 1}
    assert prime_factorization(1) == {}
    g, x, y = extended_gcd(30, 18)
    assert g == 6 and 30 * x + 18 * y == g
    assert gcd(48, 36) == 12
    assert mod_pow(2, 10, 1000) == 24
    with pytest.raises(ValueError):
        mod_pow(2, -1, 5)
    assert binomial(10, 3) == 120 and binomial(5, 9) == 0
    assert divisors(28) == [1, 2, 4, 7, 14, 28]


def test_bits():
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([]) == 0
    assert is_power_of_two(16) and not is_power_of_two(0) and not is_power_of_two(18)
    assert count_bits(0b1011) == 3
    assert swap_bits(0b1000, 3, 0) == 0b0001
    assert {tuple(s) for s in subsets([1, 2])} == {(), (1,), (2,), (1, 2)}


def test_greedy():
    assert activity_selection([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]) == [0, 1, 3, 4]
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert fractional_knapsack([60, 100, 120], [10, 20, 30], 50) == 240.0
    assert coin_change_greedy(41, [25, 10, 5, 1]) == {25: 1, 10: 1, 5: 1, 1: 1}
    assert coin_change_greedy(3, [5, 2]) is None  # greedy can get stuck (documented)


def test_backtracking():
    assert len(generate_subsets([1, 2, 3])) == 8
    perms = {tuple(p) for p in generate_permutations([1, 2, 3])}
    assert perms == set(itertools.permutations([1, 2, 3]))
    assert len(n_queens(4)) == 2 and len(n_queens(8)) == 92


def test_two_pointers():
    assert two_pointer_pair([-1, 0, 1, 2], 1) == (0, 3)
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert container_with_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert min_window_substring("ADOBECODEBANC", "ABC") == "BANC"
    assert trap_rain_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]


def test_segment_tree_and_fenwick():
    data = [1, 3, 5, 7, 9, 11]
    seg = SegmentTree(data)
    assert seg.range_sum(1, 3) == 15
    seg.update(2, 10)
    assert seg.range_sum(0, 5) == 41  # 36 - 5 + 10 after update
    with pytest.raises(IndexError):
        seg.range_sum(0, 99)
    bit = FenwickTree(6)
    for i, v in enumerate(data):
        bit.add(i, v)
    assert bit.range_sum(1, 3) == 15
    bit.add(2, 5)
    assert bit.prefix_sum(5) == 41
    assert bit.range_sum(2, 2) == 10


def test_trie_and_dsu():
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") and trie.starts_with("app")
    assert not trie.search("app") and not trie.starts_with("banana")
    dsu = DSU(5)
    assert dsu.union(0, 1) and not dsu.union(0, 1)
    dsu.union(1, 2)
    assert dsu.connected(0, 2) and not dsu.connected(0, 3)


def test_graphs_advanced():
    dag = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
    order = topological_sort(dag)
    assert order.index("a") < order.index("b") < order.index("d")
    cyclic = {"a": ["b"], "b": ["a"]}
    with pytest.raises(ValueError):
        topological_sort(cyclic)
    edges = [("a", "b", 1), ("a", "c", 4), ("b", "c", 2), ("b", "d", 5), ("c", "d", 1)]
    total, chosen = kruskal_mst(edges, 0)
    assert total == 4.0 and len(chosen) == 3
    wg = {
        "a": {"b": 1, "c": 4},
        "b": {"a": 1, "c": 2, "d": 5},
        "c": {"a": 4, "b": 2, "d": 1},
        "d": {"b": 5, "c": 1},
    }
    ptotal, _ = prim_mst(wg, "a")
    assert ptotal == 4.0
    assert is_bipartite({"a": ["b"], "b": ["a", "c"], "c": ["b"]})
    assert not is_bipartite({"a": ["b", "c"], "b": ["a", "c"], "c": ["a", "b"]})
    comps = connected_components({"a": ["b"], "b": ["a"], "c": []})
    assert sorted(sorted(c) for c in comps) == [["a", "b"], ["c"]]


def test_dp_advanced():
    assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert coin_change_min([1, 2, 5], 11) == 3
    assert coin_change_min([2], 3) == -1
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert house_robber([1, 2, 3, 1]) == 4
    assert house_robber([]) == 0


def test_linked_list_algos_and_heap_problems():
    from dsa.structures import LinkedList

    ll = LinkedList([1, 2, 3])
    head = ll._head
    rev = reverse_linked_list(head)
    vals = []
    node = rev
    while node is not None:
        vals.append(node.value)
        node = node.next
    assert vals == [3, 2, 1]
    assert not has_cycle(head)  # head is now tail after reversal? chain still acyclic
    cyclic = LinkedList([1, 2, 3])
    cyclic._tail.next = cyclic._head  # type: ignore[union-attr]
    assert has_cycle(cyclic._head)
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_randomised_oracle_spot_checks():
    rng = random.Random(2024)
    for _ in range(50):
        xs = [rng.randint(0, 9) for _ in range(rng.randint(0, 12))]
        assert sliding_window_maximum(xs, 1) == xs if xs else True
        if xs:
            assert sliding_window_maximum(xs, len(xs)) == [max(xs)]
