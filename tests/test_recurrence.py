import pytest

from algorithms.recurrence import gcd_iterative, gcd_recursive


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("a, b, expected", [
    (48, 18, 6),
    (18, 48, 6),
    (7, 7, 7),
    (13, 17, 1),
    (0, 5, 5),
    (5, 0, 5),
    (0, 0, 0),
    (-48, 18, 6),
    (48, -18, 6),
    (-48, -18, 6),
    (-5, 0, 5),
])
def test_gcd(gcd, a, b, expected):
    assert gcd(a, b) == expected


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("a, b", [(1.5, 2), (2, "3"), (True, 5), (None, 1)])
def test_gcd_invalid_type(gcd, a, b):
    with pytest.raises(TypeError):
        gcd(a, b)
