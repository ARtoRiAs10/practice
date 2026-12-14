"""Algorithm / data-structure classifier (Codeforces-style problem advisor).

Given Codeforces tags and/or a plain-English problem description, recommend
the canonical technique (and its expected CF rating band, 800–2000+).

This is a *rule-based advisor* for practice/learning: tag mapping follows
the official CF tag vocabulary; text signals are ordered most-specific first
(e.g. "shortest path" beats generic "graph").
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Recommendation:
    primary: str  # canonical algorithm / data structure name
    alternatives: tuple[str, ...]
    cf_band: str  # expected Codeforces rating band, e.g. "1600-1800"
    rationale: str
    modules: tuple[str, ...] = field(default_factory=tuple)  # where to find it in dsa/


# ── Tag mapping (CF tags → recommendation) ───────────────────────────────────
_TAG_MAP: dict[str, Recommendation] = {
    "dp": Recommendation(
        "Dynamic programming (tabulation/memoisation)",
        ("knapsack", "LIS", "edit distance"),
        "1400-2000",
        "Optimal substructure + overlapping subproblems.",
        ("dsa.dp",),
    ),
    "greedy": Recommendation(
        "Greedy choice with exchange argument",
        ("activity selection", "interval scheduling"),
        "1300-1700",
        "Local optimum leads to global optimum (sort by finish/density).",
        ("dsa.greedy",),
    ),
    "graphs": Recommendation(
        "Graph traversal (BFS/DFS)",
        ("DSU connectivity", "topological sort"),
        "1400-1800",
        "Model relations as vertices/edges, then traverse.",
        ("dsa.graphs", "dsa.graphs_adv"),
    ),
    "dfs and similar": Recommendation(
        "DFS / iterative deepening",
        ("flood fill", "topological sort"),
        "1300-1700",
        "Explore-component / path-enumeration structure.",
        ("dsa.graphs", "dsa.graphs_adv"),
    ),
    "bfs": Recommendation(
        "Breadth-first search",
        ("0-1 BFS", "Dijkstra (unweighted)"),
        "1300-1600",
        "Level-order = shortest paths in unweighted graphs.",
        ("dsa.graphs",),
    ),
    "shortest paths": Recommendation(
        "Dijkstra (non-negative weights)",
        ("Bellman-Ford (negative edges)", "Floyd-Warshall (all pairs)"),
        "1600-1900",
        "Relax edges in distance order with a priority queue.",
        ("dsa.graphs",),
    ),
    "trees": Recommendation(
        "Binary tree traversals / BST",
        ("DSU on tree (small-to-large)", "segment tree"),
        "1400-1800",
        "Hierarchical structure with subtree queries.",
        ("dsa.structures", "dsa.trees_adv"),
    ),
    "data structures": Recommendation(
        "Segment tree / Fenwick tree",
        ("hash map", "DSU", "ordered set"),
        "1600-2000",
        "Range queries/updates or set membership bottlenecks.",
        ("dsa.trees_adv",),
    ),
    "dsu": Recommendation(
        "Disjoint-set union (union-find)",
        ("BFS components",),
        "1500-1800",
        "Dynamic connectivity without deletions.",
        ("dsa.trees_adv",),
    ),
    "math": Recommendation(
        "Modular arithmetic / combinatorics",
        ("gcd/extended Euclidean", "sieve"),
        "1200-1800",
        "Closed-form number theory instead of simulation.",
        ("dsa.maths",),
    ),
    "number theory": Recommendation(
        "Sieve + prime factorisation",
        ("extended gcd", "modular exponentiation"),
        "1400-1900",
        "Divisor/prime structure of the constraints.",
        ("dsa.maths",),
    ),
    "combinatorics": Recommendation(
        "Binomial coefficients / inclusion-exclusion",
        ("DP counting",),
        "1500-2000",
        "Counting combinations with exact big integers.",
        ("dsa.maths", "dsa.dp"),
    ),
    "strings": Recommendation(
        "KMP / Z-algorithm / rolling hash",
        ("suffix structures", "Manacher (palindromes)"),
        "1600-2000",
        "Linear pattern matching / substring queries.",
        ("dsa.strings",),
    ),
    "hashing": Recommendation(
        "Hash map / rolling hash",
        ("sorting + two pointers",),
        "1300-1700",
        "O(1) membership or substring identity via hashing.",
        ("dsa.strings", "dsa.two_pointers"),
    ),
    "sorting": Recommendation(
        "Comparison sort + binary search",
        ("radix/counting sort", "heap k-way merge"),
        "1100-1500",
        "Sorted order unlocks two-pointers/binary search.",
        ("dsa.sorting", "dsa.searching"),
    ),
    "binary search": Recommendation(
        "Binary search (on answer)",
        ("ternary/parametric search",),
        "1400-1800",
        "Feasibility is monotone in the answer.",
        ("dsa.searching",),
    ),
    "two pointers": Recommendation(
        "Two pointers / sliding window",
        ("binary search", "prefix sums"),
        "1200-1600",
        "Monotone window shrinks/grows in linear time.",
        ("dsa.two_pointers",),
    ),
    "bitmasks": Recommendation(
        "Bitmask DP / XOR tricks",
        ("subset enumeration",),
        "1700-2000+",
        "State fits in 2^n masks; XOR cancels duplicates.",
        ("dsa.bits", "dsa.dp"),
    ),
    "brute force": Recommendation(
        "Brute force with pruning",
        ("meet-in-the-middle",),
        "800-1300",
        "Search space is small enough to enumerate.",
        ("dsa.backtracking",),
    ),
    "implementation": Recommendation(
        "Direct simulation / careful implementation",
        ("sorting", "hashing"),
        "800-1400",
        "Specification-following beats cleverness.",
        (),
    ),
    "constructive algorithms": Recommendation(
        "Constructive greedy building",
        ("backtracking search",),
        "1300-1800",
        "Build a valid object step by step with invariants.",
        ("dsa.greedy", "dsa.backtracking"),
    ),
    "divide and conquer": Recommendation(
        "Divide and conquer (merge sort / CDQ)",
        ("segment tree",),
        "1500-1900",
        "Split problem, solve halves, combine.",
        ("dsa.sorting", "dsa.trees_adv"),
    ),
    "probabilities": Recommendation(
        "Linearity of expectation / combinatorics",
        ("DP over probabilities",),
        "1700-2000+",
        "Expectation linearity avoids distributions.",
        ("dsa.maths", "dsa.dp"),
    ),
    "schedules": Recommendation(
        "Greedy scheduling by deadlines",
        ("DSU scheduling", "heap scheduling"),
        "1500-1900",
        "Earliest-deadline / union-find slot assignment.",
        ("dsa.greedy", "dsa.structures"),
    ),
    "meet-in-the-middle": Recommendation(
        "Meet-in-the-middle enumeration",
        ("branch and bound",),
        "1800-2000+",
        "Split into halves ~2^(n/2) each and combine.",
        ("dsa.backtracking", "dsa.bits"),
    ),
    "2-sat": Recommendation(
        "2-SAT via implication graphs + SCC",
        ("backtracking with propagation",),
        "1900-2000+",
        "Boolean implications as directed graph SCCs.",
        ("dsa.graphs_adv",),
    ),
    "chinese remainder theorem": Recommendation(
        "CRT / extended Euclidean",
        ("modular inverse via Fermat",),
        "1700-2000",
        "Simultaneous congruences via extended gcd.",
        ("dsa.maths",),
    ),
    "geometry": Recommendation(
        "Computational geometry basics",
        ("convex hull (monotone chain)",),
        "1500-2000",
        "Cross products, sorting by polar angle.",
        (),
    ),
    "game theory": Recommendation(
        "Win/lose DP (normal play)",
        ("nim-sum (xor)",),
        "1600-2000",
        "Terminal positions + xor invariants.",
        ("dsa.dp", "dsa.bits"),
    ),
    "interactive": Recommendation(
        "Interactive probing strategy",
        ("binary search", "adaptive queries"),
        "1400-2000",
        "Each query must buy maximal information.",
        ("dsa.searching",),
    ),
}

# ── Text signals (most specific first) ───────────────────────────────────────
_TEXT_RULES: list[tuple[tuple[str, ...], str]] = [
    (("dynamic programming",), "dp"),
    (("shortest path", "minimum territory", "minimize the total cost to reach"), "shortest paths"),
    (
        ("range sum", "sum range", "sum of subarray", "range quer", "queries of sum"),
        "data structures",
    ),
    (("range update", "point update", "update point"), "data structures"),
    (("connected component", "connectivity", "disjoint groups"), "dsu"),
    (("longest increasing", "increasing subsequence"), "dp"),
    (("knapsack", "capacity", "weight limit", "maximize value"), "dp"),
    (("minimum coins", "minimum number of coins", "fewest coins", "coin change"), "dp"),
    (("edit distance", "convert string", "minimum operations to convert"), "dp"),
    (("palindrom",), "strings"),
    (("pattern matching", "find pattern", "substring occurrences"), "strings"),
    (("subarray with sum", "at most k distinct", "sliding window", "window"), "two pointers"),
    (("sorted array", "search in sorted"), "binary search"),
    (("trapping rain", "container with most water"), "two pointers"),
    (("activity selection", "non-overlapping", "schedule meetings"), "greedy"),
    (("fractional knapsack", "value density"), "greedy"),
    (("topological", "course schedule", "prerequisites"), "graphs"),
    (("bipartite", "two-color", "two coloring"), "graphs"),
    (("minimum spanning", "connect all cities with minimum"), "graphs"),
    (("xor", "single number", "appears once"), "bitmasks"),
    (("prime", "divisors", "factorization", "gcd"), "number theory"),
    (("subsets", "power set"), "bitmasks"),
    (("permutations", "arrangements of"), "brute force"),
    (("queens", "n-queens"), "brute force"),
]


def _band_rank(band: str) -> int:
    return int(band.split("-")[0].rstrip("+"))


def classify_by_tags(tags) -> Recommendation:
    """Classify by Codeforces-style tags (iterable of strings)."""
    normalised = [str(t).strip().lower() for t in tags]
    best: Recommendation | None = None
    for tag in normalised:
        rec = _TAG_MAP.get(tag)
        if rec and (best is None or _band_rank(rec.cf_band) > _band_rank(best.cf_band)):
            best = rec
    if best is not None:
        return best
    return Recommendation(
        "Implementation / brute force",
        ("sorting", "hash map"),
        "800-1400",
        f"No specialised technique detected for tags {normalised!r}; "
        "start with simulation + sorting/hashing, then optimise.",
        (),
    )


def classify_by_problem(text: str, tags=None) -> Recommendation:
    """Classify by problem-statement keywords (falls back to tags)."""
    lowered = (text or "").lower()
    for keywords, tag in _TEXT_RULES:
        if any(k in lowered for k in keywords):
            rec = _TAG_MAP[tag]
            return Recommendation(
                rec.primary,
                rec.alternatives,
                rec.cf_band,
                f"Matched signal {keywords!r} in problem text → {tag}. " + rec.rationale,
                rec.modules,
            )
    if tags:
        return classify_by_tags(tags)
    return Recommendation(
        "Implementation / brute force",
        ("sorting", "hash map", "two pointers"),
        "800-1400",
        "No decisive signal in the statement; simulate carefully and "
        "look for monotonicity/structure.",
        (),
    )


def rating_band_for(primary: str) -> str:
    """CF rating band for a recommendation primary name (lookup helper)."""
    for rec in _TAG_MAP.values():
        if rec.primary == primary:
            return rec.cf_band
    return "800-1400"
