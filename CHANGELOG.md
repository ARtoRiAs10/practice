# Changelog

## [Unreleased] — expansion: full CF≤2000 curriculum + classifier + visual traces
### Added
- Modules: `strings` (KMP/rolling hash/palindrome/anagrams), `maths`
  (gcd/sieve/factorisation/modpow/binomial/divisors), `bits` (XOR tricks,
  subsets), `greedy`, `backtracking` (subsets/permutations/N-Queens),
  `two_pointers` (3-sum, min-window, rain trap, sliding max),
  `trees_adv` (segment tree, Fenwick, Trie, DSU), `graphs_adv` (topo sort,
  Kruskal, Prim, bipartite, components), DP additions (LIS O(n log n),
  coin change, edit distance, house robber), linked-list/heap classics.
- `dsa/classifier.py`: CF-tag + problem-text → technique + rating band advisor;
  `dsa classify` CLI subcommand; Streamlit Classifier tab.
- `dsa/trace.py`: step-by-step execution traces; Streamlit ▶ Step-by-step tab
  (slider through sort/search/Dijkstra/knapsack snapshots).
- Tests: 82 → **124** (new-module units, classifier, traces, BDD scenarios, CLI).

## [1.0.0] — initial production build (branch `production-grade-upgrade`)
Repo previously contained only an Apache-2.0 LICENSE. Built from scratch:
### Added
- `dsa` library: sorting (bubble/insertion/merge/quick), searching
  (linear/binary), structures (Stack, Queue, LinkedList, iterative BST,
  MinHeap), graphs (BFS, iterative DFS, Dijkstra, shortest path),
  DP (fibonacci, knapsack, LCS, two-sum) — typed, validated, documented.
- `dsa` CLI console script with exit codes; Streamlit playground.
- 82 tests (unit/oracle/BDD/CLI/Streamlit smoke), ~97% coverage, CI gates.
- Empiricial complexity benchmarks (`benchmarks/bench.py`).
- License: **GNU GPL-3.0-or-later** (per instruction; replaces Apache-2.0).
