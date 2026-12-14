"""Classifier tests: CF tags + problem-text signals + rating bands."""

import pytest

from dsa.classifier import classify_by_problem, classify_by_tags, rating_band_for


def test_classify_dp_tags():
    rec = classify_by_tags(["dp"])
    assert "Dynamic programming" in rec.primary
    assert rec.cf_band == "1400-2000"
    assert "dsa.dp" in rec.modules


def test_classify_highest_band_wins():
    rec = classify_by_tags(["implementation", "data structures"])
    assert "Segment tree" in rec.primary  # 1600+ beats implementation band


def test_classify_unknown_tags_fallback():
    rec = classify_by_tags(["quantum-entanglement"])
    assert rec.cf_band.startswith("800")


@pytest.mark.parametrize(
    "text,expect",
    [
        ("find the shortest path in a weighted graph", "Dijkstra"),
        ("dynamic programming delivery", "Dynamic programming"),
        (
            "sorted array, many sum range queries",
            "Segment tree",
        ),  # range sum signal wins by order? sorted binary checked later in list order
        ("minimum number of coins to make change", "Dynamic programming"),
        ("find all connected components in the network", "Disjoint-set"),
        ("longest palindromic substring", "KMP"),
    ],
)
def test_classify_problem_signals(text, expect):
    rec = classify_by_problem(text)
    assert (
        expect.lower() in rec.primary.lower()
        or expect.lower() in " ".join(rec.alternatives).lower()
    ), rec


def test_classify_problem_falls_back_to_tags():
    rec = classify_by_problem("a story about a farmer", tags=["greedy"])
    assert "Greedy" in rec.primary


def test_rating_bands_increase_with_technique_difficulty():
    def band_of(tag):
        return int(classify_by_tags([tag]).cf_band.split("-")[0].rstrip("+"))

    assert band_of("implementation") < band_of("dp") <= band_of("bitmasks")


def test_rating_band_for_lookup():
    assert rating_band_for("Dynamic programming (tabulation/memoisation)") == "1400-2000"
    assert rating_band_for("nonexistent") == "800-1400"
