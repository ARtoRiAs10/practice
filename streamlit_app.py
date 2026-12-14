"""Streamlit playground for the DSA library (free deploy: Streamlit Cloud).

Run locally: pip install streamlit && streamlit run streamlit_app.py
"""
from __future__ import annotations

import streamlit as st

from dsa.classifier import classify_by_problem
from dsa.dp import fibonacci, longest_common_subsequence, two_sum
from dsa.graphs import bfs, dfs, dijkstra, shortest_path
from dsa.searching import binary_search
from dsa.sorting import SORTS
from dsa.trace import (
    trace_binary_search,
    trace_bubble_sort,
    trace_dijkstra,
    trace_insertion_sort,
    trace_knapsack_rows,
    trace_merge_sort,
    trace_quick_sort,
)

st.set_page_config(page_title="DSA Playground", layout="wide")
st.title("🧮 DSA Playground")
st.caption("Pick an algorithm, give it input, run it — all from the `dsa` library.")

tab_sort, tab_search, tab_graph, tab_dp, tab_steps, tab_cls = st.tabs(
    ["Sort", "Search", "Graphs", "DP", "▶ Step-by-step", "🎯 Classifier"])

with tab_sort:
    algo = st.selectbox("Algorithm", list(SORTS))
    raw = st.text_input("Numbers (comma-separated)", "5,2,9,1,7,3")
    if st.button("Sort", key="sort-btn"):
        try:
            nums = [int(x) for x in raw.split(",") if x.strip()]
            st.write("Sorted:", SORTS[algo](nums))
        except ValueError:
            st.error("Please enter comma-separated integers.")

with tab_search:
    target = st.number_input("Target", value=7)
    raw2 = st.text_input("Sorted numbers (comma-separated)", "1,3,5,7,9,11")
    if st.button("Search", key="search-btn"):
        try:
            nums = sorted(int(x) for x in raw2.split(",") if x.strip())
            st.write(f"Index of {target}:", binary_search(nums, int(target)))
        except ValueError:
            st.error("Please enter comma-separated integers.")

with tab_graph:
    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }
    unweighted = {k: list(v) for k, v in graph.items()}
    st.write("Graph:", graph)
    if st.button("Run BFS/DFS/Dijkstra", key="graph-btn"):
        st.write("BFS from A:", bfs(unweighted, "A"))
        st.write("DFS from A:", dfs(unweighted, "A"))
        st.write("Dijkstra from A:", dijkstra(graph, "A"))
        st.write("Shortest A→D:", shortest_path(graph, "A", "D"))

with tab_dp:
    n = st.number_input("Fibonacci n", min_value=0, max_value=90, value=10)
    if st.button("Compute fib", key="fib-btn"):
        st.write(f"fib({int(n)}) =", fibonacci(int(n)))
    a = st.text_input("LCS string A", "ABCBDAB")
    b = st.text_input("LCS string B", "BDCABA")
    if st.button("LCS length", key="lcs-btn"):
        st.write("LCS length:", longest_common_subsequence(a, b))
    raw3 = st.text_input("Two-sum numbers", "2,7,11,15")
    tgt = st.number_input("Two-sum target", value=9)
    if st.button("Two sum", key="two-btn"):
        try:
            nums = [int(x) for x in raw3.split(",") if x.strip()]
            st.write("Indices:", two_sum(nums, int(tgt)))
        except ValueError as exc:
            st.error(str(exc))


# ── Step-by-step visual traces ───────────────────────────────────────────────
with tab_steps:
    st.subheader("Watch the algorithm think, step by step")
    kind = st.selectbox(
        "Trace", ["bubble sort", "insertion sort", "quick sort", "merge sort",
                  "binary search", "dijkstra", "knapsack dp"]
    )
    if kind == "binary search":
        steps = list(trace_binary_search([1, 3, 5, 7, 9, 11, 13], 7))
        idx = st.slider("Step", 0, len(steps) - 1, value=0, key="bin-step")
        desc, snap = steps[idx]
        st.write(desc)
        st.bar_chart(snap["items"])
        st.write(f"lo={snap['lo']} mid={snap['mid']} hi={snap['hi']}")
    elif kind == "dijkstra":
        g = {"A": {"B": 1, "C": 4}, "B": {"A": 1, "C": 2, "D": 5},
             "C": {"A": 4, "B": 2, "D": 1}, "D": {"B": 5, "C": 1}}
        steps = list(trace_dijkstra(g, "A"))
        idx = st.slider("Step", 0, len(steps) - 1, value=0, key="dij-step")
        desc, snap = steps[idx]
        st.write(desc)
        st.write("distances:", snap)
    elif kind == "knapsack dp":
        steps = list(trace_knapsack_rows([60, 100, 120], [10, 20, 30], 50))
        idx = st.slider("Step", 0, len(steps) - 1, value=0, key="knap-step")
        desc, snap = steps[idx]
        st.write(desc)
        st.bar_chart(snap)
    else:
        raw_steps = st.text_input("Numbers for sorting trace", "5,2,9,1,7,3", key="trace-nums")
        try:
            nums = [int(x) for x in raw_steps.split(",") if x.strip()]
        except ValueError:
            nums = []
        tracer = {"bubble sort": trace_bubble_sort, "insertion sort": trace_insertion_sort,
                  "quick sort": trace_quick_sort, "merge sort": trace_merge_sort}[kind]
        steps = list(tracer(nums)) if nums else []
        if steps:
            idx = st.slider("Step", 0, len(steps) - 1, value=0, key=f"sort-step-{kind}")
            desc, snap = steps[idx]
            st.write(desc)
            st.bar_chart(snap)

# ── Classifier ───────────────────────────────────────────────────────────────
with tab_cls:
    st.subheader("Which algorithm does this problem need?")
    problem_text = st.text_area(
        "Problem statement (or keywords)",
        "You have a weighted graph. Find the shortest path from the start vertex.",
    )
    all_tags = ["dp", "greedy", "graphs", "trees", "data structures", "strings",
                "hashing", "sorting", "binary search", "two pointers", "bitmasks",
                "math", "number theory", "brute force", "shortest paths", "dsu"]
    picked = st.multiselect("Codeforces tags (optional)", all_tags, default=["graphs"])
    if st.button("Classify", key="cls-btn"):
        rec = classify_by_problem(problem_text, tags=picked or None)
        st.success(f"**{rec.primary}**")
        st.write(f"CF band: **{rec.cf_band}**")
        st.write("Alternatives:", ", ".join(rec.alternatives) or "—")
        st.write(rec.rationale)
        if rec.modules:
            st.write("In this library:", ", ".join(rec.modules))
