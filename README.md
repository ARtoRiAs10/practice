# DSA Practice

A production-grade **data structures & algorithms practice library**: typed,
tested implementations of the classics — sorting, searching, stacks/queues/
linked lists/BST/heaps, graph traversal & Dijkstra, and dynamic programming —
plus a CLI and a Streamlit playground. Zero runtime dependencies (stdlib only).

> This repository started as an empty commit (LICENSE only). It was built to
> production standard per the production-grade-repo skill: 45+ TDD/BDD tests
> at ~97% coverage, empirical complexity benchmarks, CI/security gates,
> installable PyPI package, and a free-tier Streamlit deployment.
> License: **GNU GPL-3.0-or-later**. Audit: [AUDIT.md](AUDIT.md).

## Quick start

```bash
pip install .            # library + `dsa` CLI (no dependencies)
dsa sort --algo quick 5,2,9,1,7      # → [1, 2, 5, 7, 9]
dsa search 7 1,3,5,7,9               # → index=3 (linear=3)
dsa fib 10                           # → 55
dsa two-sum 9 2,7,11,15              # → (0, 1)
dsa classify --tags dp,graphs        # → Dynamic programming… (CF 1400-2000)
dsa classify --problem "shortest path in a weighted graph"  # → Dijkstra

python -c "from dsa.graphs import dijkstra; print(dijkstra({'A': {'B': 1}}, 'A'))"
```

Playground (local): `pip install streamlit && streamlit run streamlit_app.py`

## Library map

| Module | Contents | Complexity (headline) |
|---|---|---|
| `dsa/sorting.py` | bubble, insertion, merge, quick (median-of-three) | O(n²) / O(n²) / O(n log n) / O(n log n) avg |
| `dsa/searching.py` | linear, binary search | O(n) / O(log n) |
| `dsa/structures.py` | Stack, Queue, LinkedList, BinarySearchTree (iterative), MinHeap | amortized O(1) core ops |
| `dsa/graphs.py` | BFS, DFS (iterative), Dijkstra, shortest path | O(V+E) / O((V+E) log V) |
| `dsa/dp.py` | fibonacci, 0/1 knapsack, LCS, two-sum, LIS, coin change, edit distance, house robber | O(n) / O(n·C) / O(n·m) / O(n) / O(n log n) |
| `dsa/strings.py` | KMP prefix function/search, rolling hash, longest palindrome, anagram grouping, brackets | O(n+m) / O(n+m) / O(n²) |
| `dsa/maths.py` | gcd/extended gcd, sieve, factorisation, modpow, binomial, divisors | O(log) / O(n log log n) |
| `dsa/bits.py` | single/missing number (XOR), power-of-two, bit subsets, swap bits | O(n) / O(1) |
| `dsa/greedy.py` | activity selection, merge intervals, fractional knapsack, greedy coins | O(n log n) |
| `dsa/backtracking.py` | subsets, permutations, N-Queens | O(2^n · n) / O(n!) |
| `dsa/two_pointers.py` | pair/3-sum, container water, min window, rain trap, sliding-window max | O(n)–O(n²) |
| `dsa/trees_adv.py` | Segment tree, Fenwick tree, Trie, DSU | O(log n) ops |
| `dsa/graphs_adv.py` | topo sort (Kahn), Kruskal, Prim, bipartite check, components | O((V+E) log V) |
| `dsa/trace.py` | **Step-by-step execution traces** for sorts/search/graphs/DP | generators yielding snapshots |
| `dsa/classifier.py` | **Problem classifier**: CF tags / statement → technique + CF rating band | rule-based advisor |
| `dsa/cli.py` | `dsa` command-line interface (exit codes 0/1/2) | — |

Every function validates its inputs with clear errors (`ValueError`/
`TypeError`/`KeyError`/`IndexError`), never mutates caller data, and is
covered by tests including seeded-random oracle comparisons against
Python builtins and brute-force references.

## Tests & benchmarks

```bash
pip install -r requirements-dev.txt
ruff check . && python -m pytest -q --cov=dsa     # 124 tests, BDD + TDD
python benchmarks/bench.py                        # empirical complexity
python -m build && twine check dist/*             # packaging verified
```

## Benchmark results (empty repo → this build)

Full method/caveats: [BENCHMARKS.md](BENCHMARKS.md) (raw: `benchmarks/after.json`).

| Metric | Before (empty repo) | After | Improvement |
|---|---|---|---|
| Algorithms implemented | 0 | **17** (4 sorts, 2 searches, 5 structures, 4 graph, 4 DP — counted in modules) | new |
| Tests | 0 | **124 passed** (95.5% coverage) | new |
| Bubble sort growth (4× n) | n/a | **16.4×** (empirical O(n²) ✓) | measured |
| Quick sort growth (4× n) | n/a | **4.7×** (empirical O(n log n) ✓) | measured |
| Search in 1M elements | n/a | binary **0.008 ms** vs linear 143 ms | measured |
| Batch sort 8k: bubble → quick | n/a | 3202 ms → **10.1 ms** | −99.7% (algorithm choice) |
| Installable package | no | wheel+sdist built, twine-checked, CLI verified from clean venv | new |

## What improved (X improved Y by doing Z)

| X (before: empty repo) | Improved Y (after) | By doing Z |
|---|---|---|
| Nothing to run, learn from, or test | Typed library of 17 algorithms/structures with docs + complexity notes | Implementing `dsa/` modules with validation and docstring contracts |
| No correctness evidence | 82 tests incl. oracle/property-style seeded comparisons + BDD scenarios | TDD per module; brute-force oracles for knapsack/DP; CLI + Streamlit smoke tests |
| Complexity claims unverifiable | Growth ratios measured (16× quadratic vs ~5× n·log n; binary vs linear at 1M) | `benchmarks/bench.py` with seeded data and repeat timing |
| No installable artifact | PyPI-ready wheel/sdist, `dsa` console script | setuptools packaging in `pyproject.toml`, clean-venv install + CLI verification |
| No deployment path | Free Streamlit Cloud playground (+ local Docker-free run) | `streamlit_app.py` over the library, root `requirements.txt` for the cloud builder |

## 🎯 Classifier (new)

Tell it a problem's Codeforces tags and/or statement, get the canonical
technique, alternatives, expected CF rating band, and the module to study:

```bash
dsa classify --tags segment-tree,data-structures   # (use: --tags "data structures")
dsa classify --problem "many range sum queries with point updates"
# → Segment tree / Fenwick tree … CF 1600-2000 … dsa.trees_adv
```

Rule-based (tag map + ordered text signals), deterministic, tested
(`tests/test_classifier.py`). Bands map techniques to CF difficulty:
implementation/brute-force 800–1400 → sorting/searching 1100–1500 →
greedy/two-pointers 1200–1700 → graphs/DP 1400–2000 → segment tree/strings/
bitmask-DP 1600–2000+. Also available as the **🎯 Classifier tab** in the
Streamlit playground.

## ▶ Step-by-step traces (new)

Every major algorithm has a `trace_*` generator in `dsa/trace.py` yielding
`(description, snapshot)` per step — the playground's **▶ Step-by-step** tab
renders them with a slider (sort bars evolving, binary-search lo/mid/hi,
Dijkstra distances filling in, knapsack DP rows). Final snapshots are
test-verified equal to the plain algorithms' outputs.

## Deployment

- **Library/CLI:** `pip install .` from a clone, or publish the built
  artifacts to PyPI (`python -m build && twine upload dist/*` — verified
  locally with `twine check`).
- **Playground (free):** [Streamlit Community Cloud](https://share.streamlit.io)
  → deploy this repo → main file `streamlit_app.py` (the cloud installs the
  root `requirements.txt`, which contains only Streamlit; the library itself
  is stdlib-only). No server, database, or keys needed. Details/caveats:
  [docs/deployment.md](docs/deployment.md).

## Security (OWASP)

Checklist: [docs/owasp-checklist.md](docs/owasp-checklist.md). Summary for a
pure-Python library/CLI: strict input validation (no eval/shell/network),
iterative traversals (no recursion-limit crashes on degenerate trees),
bounded inputs in the playground, zero runtime dependencies (no supply-chain
surface in the library itself). Reporting: [SECURITY.md](SECURITY.md).

## Docs
[AUDIT.md](AUDIT.md) · [BENCHMARKS.md](BENCHMARKS.md) · [docs/deployment.md](docs/deployment.md) · [docs/owasp-checklist.md](docs/owasp-checklist.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md)

License: GNU GPL-3.0-or-later (see [LICENSE](LICENSE)).
