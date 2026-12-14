# Benchmarks — before/after

Reproduce: `python benchmarks/bench.py --json benchmarks/after.json`

## Before → after
Before = commit `f7799e0` (LICENSE only — nothing to measure, `benchmarks/before.json`).
After = this build, measured on this machine (Python 3.12, seeded RNG 42, repeat=3 means).

| Metric | Before | After |
|---|---|---|
| Algorithms/structures | 0 | 4 sorts, 2 searches, 5 structures, 4 graph algos, 4 DP |
| Tests | 0 | 124 passed, 95.5% coverage (post-expansion) |
| Bubble sort 2k→8k growth | n/a | 195→3202 ms (**16.4×** ≈ O(n²) ✓) |
| Insertion growth | n/a | 88→1346 ms (**15.3×** ≈ O(n²) ✓) |
| Merge growth | n/a | 3.3→17.2 ms (**5.3×** ≈ O(n log n) ✓) |
| Quick growth | n/a | 2.2→10.1 ms (**4.7×** ≈ O(n log n) ✓) |
| Search 1M elements (last) | n/a | binary **0.008 ms** vs linear 143 ms |
| Dijkstra dense n=200 | n/a | 10.9 ms |
| Package build | n/a | wheel+sdist, twine PASSED, clean-venv CLI verified |

Raw data: `benchmarks/before.json`, `benchmarks/after.json`.
Caveats: absolute ms are machine-specific; the *growth ratios* are the
complexity evidence. Python's built-in `sorted` (Timsort) beats these
hand-written sorts — that's expected and not the point of a practice library.

## Expansion benchmarks (added with the classifier/advanced modules)

Measured in the same `benchmarks/after.json` run:

| Metric | Result |
|---|---|
| Range-sum ×200 queries over n=100k | segment tree **0.34 ms** · fenwick 0.39 ms · naive slice-sum 0.98 ms |
| KMP vs naive substring search (100k, no match) | KMP 13.9 ms vs naive-slice 10.6 ms — CPython slice compare is C-speed; KMP's win is the *guaranteed-linear comparison count*, not constant factor. Reported honestly, no speedup claimed. |
| Classifier | rule-based (no timing claim); correctness covered by unit/BDD tests |
