import random

import pytest

from dsa.searching import binary_search, linear_search
from dsa.sorting import SORTS


@pytest.fixture(params=sorted(SORTS))
def sort_fn(request):
    return SORTS[request.param]


@pytest.mark.parametrize(
    "data",
    [
        [],
        [1],
        [2, 1],
        [5, 2, 9, 1, 7, 3],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [3, 3, 3],
        [-5, 0, 12, -1, 8],
        list("banana"),
        list("dcba"),
    ],
)
def test_sort_matches_builtin(sort_fn, data):
    original = list(data)
    assert sort_fn(data) == sorted(original)
    assert list(data) == original  # input never mutated


def test_sorts_on_seeded_random(sort_fn):
    rng = random.Random(1234)
    for n in (0, 1, 2, 17, 200):
        data = [rng.randint(-1000, 1000) for _ in range(n)]
        assert sort_fn(data) == sorted(data)


def test_linear_search():
    assert linear_search([5, 2, 9], 9) == 2
    assert linear_search([5, 2, 9], 7) == -1
    assert linear_search([], 1) == -1
    assert linear_search([1, 2, 2, 3], 2) == 1  # first occurrence


def test_binary_search():
    data = [1, 3, 5, 7, 9, 11]
    assert binary_search(data, 7) == 3
    assert binary_search(data, 1) == 0
    assert binary_search(data, 11) == 5
    assert binary_search(data, 4) == -1
    assert binary_search([], 1) == -1


def test_binary_search_oracle_on_seeded_data():
    rng = random.Random(99)
    data = sorted(rng.randint(0, 500) for _ in range(200))
    for target in (0, 250, 500, 501):
        idx = binary_search(data, target)
        if idx >= 0:
            assert data[idx] == target
        else:
            assert target not in data
