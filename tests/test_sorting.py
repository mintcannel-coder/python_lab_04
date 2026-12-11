import pytest

from algorithms.sorting import insertion_sort, merge_sort


@pytest.fixture(params=[insertion_sort, merge_sort])
def sort_func(request):
    return request.param


@pytest.mark.parametrize("items, expected", [
    ([], []),
    ([7], [7]),
    ([1, 2, 3, 4], [1, 2, 3, 4]),
    ([4, 3, 2, 1], [1, 2, 3, 4]),
    ([3, 1, 2, 1, 3], [1, 1, 2, 3, 3]),
    ([-3, 2, -1, 0], [-3, -1, 0, 2]),
    ([3, -2.5, 0, 1.25], [-2.5, 0, 1.25, 3]),
    ([10**400, -10**400, 0], [-10**400, 0, 10**400]),
])
def test_sorting(sort_func, items, expected):
    original = items.copy()
    result = sort_func(items)

    assert result == expected
    assert items == original
    assert result is not items


def test_sort_by_key(sort_func):
    items = [-10, 2, -3, 5]
    assert sort_func(items, key=abs) == [2, -3, 5, -10]


def test_stability(sort_func):
    items = [(2, "A"), (1, "B"), (2, "C"), (1, "D"), (2, "E")]
    result = sort_func(items, key=lambda item: item[0])

    assert result == [(1, "B"), (1, "D"), (2, "A"), (2, "C"), (2, "E")]
    assert items == [(2, "A"), (1, "B"), (2, "C"), (1, "D"), (2, "E")]


@pytest.mark.parametrize("items", [(3, 2, 1), "abc", None, {}])
def test_invalid_container(sort_func, items):
    with pytest.raises(TypeError):
        sort_func(items)
    with pytest.raises(TypeError):
        sort_func(items, key=abs)


@pytest.mark.parametrize("items", [[1, "2"], [True], [float("nan")], [float("inf")], [-float("inf")]])
def test_invalid_items(sort_func, items):
    with pytest.raises(TypeError):
        sort_func(items)


def test_invalid_key(sort_func):
    with pytest.raises(TypeError):
        sort_func([2, 1], key=42)
