import pytest

from app.operations import exponentiate, modulus


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 8),
    (5, 2, 25),
    (2, -2, 0.25),
    (10, 0, 1),
    (-2, 3, -8),
    (9, 0.5, 3),
])
def test_exponentiation(a, b, expected):
    assert exponentiate(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (10, 3, 1),
    (20, 5, 0),
    (-10, 3, 2),
    (10, -3, -2),
    (5.5, 2, 1.5),
    (0, 5, 0),
])
def test_modulus(a, b, expected):
    assert modulus(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b", [
    (-2, 0.5),
    (10, 1000),
    (0, -1),
    (float("inf"), 2),
])
def test_invalid_exponentiation(a, b):
    with pytest.raises(ValueError):
        exponentiate(a, b)


@pytest.mark.parametrize("a,b", [
    (10, 0),
    (float("inf"), 2),
    (10, float("nan")),
])
def test_invalid_modulus(a, b):
    with pytest.raises(ValueError):
        modulus(a, b)
