"""BDD steps for tests/dsa.feature."""

import pytest
from pytest_bdd import given, parsers, scenario, then, when

from dsa.graphs import shortest_path
from dsa.searching import binary_search
from dsa.sorting import quick_sort
from dsa.structures import Stack


@pytest.fixture
def ctx():
    return {}


@scenario("dsa.feature", "Sorting orders shuffled numbers")
def test_bdd_sort():
    pass


@scenario("dsa.feature", "Binary search finds a present target")
def test_bdd_search():
    pass


@scenario("dsa.feature", "Shortest path avoids the expensive direct edge")
def test_bdd_path():
    pass


@scenario("dsa.feature", "Stack is last-in first-out")
def test_bdd_stack():
    pass


@given(parsers.parse("the numbers {nums}"))
def _nums(ctx, nums):
    ctx["nums"] = [int(x) for x in nums.split(",")]


@given(parsers.parse("the sorted numbers {nums}"))
def _sorted_nums(ctx, nums):
    ctx["nums"] = [int(x) for x in nums.split(",")]


@given("a weighted graph where A to D direct costs 10 and A-B-D costs 4")
def _graph(ctx):
    ctx["graph"] = {
        "A": {"B": 2, "D": 10},
        "B": {"A": 2, "D": 2},
        "D": {"A": 10, "B": 2},
    }


@given("a stack with 1 then 2 pushed")
def _stack(ctx):
    s = Stack()
    s.push(1)
    s.push(2)
    ctx["stack"] = s


@when(parsers.parse("I sort them with {algo} sort"))
def _sort(ctx, algo):
    assert algo == "quick"
    ctx["result"] = quick_sort(ctx["nums"])


@when(parsers.parse("I binary search for {target:d}"))
def _search(ctx, target):
    ctx["idx"] = binary_search(ctx["nums"], target)


@when("I compute the shortest path from A to D")
def _path(ctx):
    ctx["path"] = shortest_path(ctx["graph"], "A", "D")


@when("I pop once")
def _pop(ctx):
    ctx["popped"] = ctx["stack"].pop()


@then(parsers.parse("the result is {expected}"))
def _result(ctx, expected):
    assert ctx["result"] == [int(x) for x in expected.split(",")]


@then(parsers.parse("the index is {idx:d}"))
def _idx(ctx, idx):
    assert ctx["idx"] == idx


@then("the path goes through B")
def _through_b(ctx):
    assert ctx["path"] == ["A", "B", "D"]


@then(parsers.parse("the popped value is {value:d}"))
def _popped(ctx, value):
    assert ctx["popped"] == value


@scenario("dsa.feature", "Classifier recommends segment tree for range queries")
def test_bdd_classifier():
    pass


@scenario("dsa.feature", "Bubble sort trace ends sorted")
def test_bdd_trace():
    pass


@given(parsers.parse('the problem text "{text}"'))
def _problem(ctx, text):
    ctx["text"] = text


@when("I classify the problem")
def _classify(ctx):
    from dsa.classifier import classify_by_problem

    ctx["rec"] = classify_by_problem(ctx["text"])


@then("the recommendation mentions Segment tree")
def _seg(ctx):
    assert "Segment tree" in ctx["rec"].primary


@when("I trace bubble sort")
def _trace(ctx):
    from dsa.trace import trace_bubble_sort

    ctx["steps"] = list(trace_bubble_sort(ctx["nums"]))


@then("the final trace snapshot is sorted")
def _trace_final(ctx):
    assert ctx["steps"][-1][1] == sorted(ctx["nums"])
