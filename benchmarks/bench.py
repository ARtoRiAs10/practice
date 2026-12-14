"""Empirical complexity + latency benchmarks (seeded, deterministic).

    python benchmarks/bench.py --json benchmarks/after.json

Measures growth ratios: doubling n should ~4x bubble/insertion (O(n²)),
~2.2x merge/quick (O(n log n)), ~2x binary search steps are not timed
directly — latency at 10k vs 1M elements shows the log growth.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import statistics
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _timeit(fn, repeat=3):
    samples = []
    for _ in range(repeat):
        t0 = time.perf_counter()
        fn()
        samples.append(time.perf_counter() - t0)
    return round(statistics.mean(samples) * 1000, 3)  # ms


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    from dsa.graphs import dijkstra
    from dsa.searching import binary_search, linear_search
    from dsa.sorting import SORTS

    rng = random.Random(42)

    def data(n):
        return [rng.randint(0, 10 * n) for _ in range(n)]

    out: dict = {}
    sizes = {}
    for name, fn in SORTS.items():
        row = {}
        for n in (2_000, 8_000):
            xs = data(n)
            row[str(n)] = _timeit(lambda fn=fn, xs=xs: fn(xs))
        row["growth_4x_n"] = round(row["8000"] / row["2000"], 2) if row["2000"] else None
        sizes[name] = row
    out["sort_ms"] = sizes

    big = sorted(data(1_000_000))
    out["search_1m_ms"] = {
        "binary_last": _timeit(lambda: binary_search(big, big[-1])),
        "linear_last": _timeit(lambda: linear_search(big, big[-1]), repeat=1),
    }

    n = 200
    dense = {i: {j: 1.0 + ((i * 7 + j) % 13) for j in range(n) if j != i} for i in range(n)}
    out["dijkstra_dense_200_ms"] = _timeit(lambda: dijkstra(dense, 0))

    # Segment tree / Fenwick range-sum vs naive slice sum (n=100k)
    from dsa.trees_adv import FenwickTree, SegmentTree

    big_data = data(100_000)
    seg = SegmentTree(big_data)
    bit = FenwickTree(len(big_data))
    for i, v in enumerate(big_data):
        bit.add(i, v)
    queries = [(rng.randint(0, 100_000 - 1000), 0) for _ in range(200)]
    queries = [(a, a + rng.randint(0, 999)) for a, _ in queries]

    def seg_queries():
        return [seg.range_sum(a, b) for a, b in queries]

    def bit_queries():
        return [bit.range_sum(a, b) for a, b in queries]

    def naive_queries():
        return [sum(big_data[a : b + 1]) for a, b in queries]

    assert seg_queries() == bit_queries() == naive_queries()
    out["range_sum_200_queries_ms"] = {
        "segment_tree": _timeit(seg_queries),
        "fenwick": _timeit(bit_queries),
        "naive_slice_sum": _timeit(naive_queries),
    }

    # KMP vs naive (pure-Python) substring search: worst case for naive
    # is a long repetitive text with a near-match pattern that never matches.
    from dsa.strings import kmp_search

    haystack = "a" * 100_000
    pattern = "aaab"

    def naive_find_all(text, pat):
        hits = []
        for i in range(len(text) - len(pat) + 1):
            if text[i : i + len(pat)] == pat:
                hits.append(i)
        return hits

    assert kmp_search(haystack, pattern) == naive_find_all(haystack, pattern) == []
    out["kmp_search_100k_nomatch_ms"] = _timeit(lambda: kmp_search(haystack, pattern))
    out["naive_python_search_ms"] = _timeit(lambda: naive_find_all(haystack, pattern))
    print(json.dumps(out, indent=2))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
