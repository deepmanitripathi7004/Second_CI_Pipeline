import importlib

module = importlib.import_module("40_gcd")


def test_basic():
    assert module.gcd(48, 18) == 6


def test_coprime():
    assert module.gcd(17, 13) == 1


def test_with_zero():
    assert module.gcd(0, 5) == 5


def test_negative():
    assert module.gcd(-12, 18) == 6
