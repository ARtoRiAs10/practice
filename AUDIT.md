# Audit — DSA Practice (initial production build, 2026-12-14)

## Origin & detection
The repository contained **exactly one file**: an Apache-2.0 LICENSE
(commit `f7799e0`). The user states it was for DSA practice. Per SKILL.md
defaults (user unreachable for clarification), it was built as a
**production-grade DSA library + CLI + Streamlit playground** (Module G:
library/CLI), stdlib-only so it runs anywhere with zero install friction.
License changed to **GNU GPL-3.0-or-later** per instruction.

## Baseline
Empty repo: 0 code files, 0 tests, 0 benchmarks, no packaging, no CI.
All "before" numbers in BENCHMARKS.md are those facts; all after-numbers
are measured on this machine with seeded data.

## What was built / fixed-by-construction
- `dsa/sorting.py` — bubble/insertion/merge/quick (median-of-three pivot,
  smaller-side recursion bounding stack depth), inputs never mutated.
- `dsa/searching.py` — linear/binary search with documented sorted-input contract.
- `dsa/structures.py` — Stack, Queue, LinkedList (tail pointer), iterative
  BST (degenerate-tree safe — verified 500-deep in tests), MinHeap.
- `dsa/graphs.py` — BFS, iterative DFS, Dijkstra (negative-weight rejection),
  shortest path reconstruction.
- `dsa/dp.py` — fibonacci (iterative), 0/1 knapsack (rolling row),
  LCS (rolling rows), two-sum (hashmap, explicit no-pair error).
- `dsa/cli.py` — `dsa` console script with exit codes (0 ok, 1 not-found, 2 usage).
- `streamlit_app.py` — playground (sort/search/graphs/DP tabs).
- Packaging: setuptools `pyproject.toml`, wheel+sdist built and
  **twine-checked clean**, installed into a fresh venv and CLI-verified.
- CI: ruff + tests (3.11/3.12, coverage gate 85%) + pip-audit/bandit + build.

## Self-audit findings addressed
| Risk | Mitigation |
|---|---|
| Recursion-depth crashes (DFS/BST on degenerate input) | Iterative implementations; degenerate-500 test |
| Silent wrong answers (two-sum no-pair, missing graph nodes) | Explicit ValueError/KeyError contracts, tested |
| Input mutation surprises | All sorts copy; search/graph treat inputs read-only |
| Bad CLI input hangs/crashes with tracebacks | Arguably-typed parsing, SystemExit with message, exit codes |
| Playground injection (eval of user text) | No eval/exec anywhere; int parsing with error display |

## Known limits
- Educational implementations: merge/quick are textbook (no introsort/Timsort
  competitiveness claims — Python's `sorted` will usually win; benchmarks
  compare *our algorithms against each other*, which is the learning point).
- `binary_search` assumes sorted input (documented); detecting disorder is O(n).
- Streamlit playground is a demo surface, not a hosted service with auth.
- Benchmarks are single-machine, seeded, repeat-timed — growth *ratios* are
  the claim, not absolute numbers.

## Gates
ruff **ok** | tests **all passing** (see BENCHMARKS for count) | coverage
**96.7%** | package build + twine **ok** | clean-venv install + CLI **ok** |
pip-audit/bandit **clean** (zero runtime deps) | Streamlit AppTest **ok**
