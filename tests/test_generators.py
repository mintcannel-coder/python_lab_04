import pytest

from algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)


GENERATORS = [generate_random, generate_sorted, generate_reversed,
              generate_nearly_sorted, generate_duplicates]
RANDOM_GENERATORS = [generate_random, generate_nearly_sorted, generate_duplicates]


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("n", [0, 1, 100])
def test_generator_size(generator, n):
    result = generator(n)
    assert isinstance(result, list)
    assert len(result) == n
    assert all(type(item) is int for item in result)


@pytest.mark.parametrize("generator", RANDOM_GENERATORS)
def test_seed_reproducibility(generator):
    assert generator(100, seed=42) == generator(100, seed=42)


def test_random_variety():
    result = generate_random(100, seed=42)
    assert len(set(result)) > 1
    assert result != generate_random(100, seed=43)


def test_sorted():
    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_reversed():
    assert generate_reversed(5) == [4, 3, 2, 1, 0]


def test_nearly_sorted():
    result = generate_nearly_sorted(100, seed=42)
    # The current generator changes each original value by at most 2.
    assert all(abs(value - index) <= 2 for index, value in enumerate(result))
    assert result != sorted(result)


def test_duplicates():
    result = generate_duplicates(100, seed=42)
    assert 1 < len(set(result)) <= 10


@pytest.mark.parametrize("generator", GENERATORS)
def test_invalid_size(generator):
    with pytest.raises(TypeError):
        generator(1.5)
    # Both versions discussed in the lab reject negative sizes.
    with pytest.raises((TypeError, ValueError)):
        generator(-1)
