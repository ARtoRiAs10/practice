# Changelog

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
