import importlib

module = importlib.import_module("33_first_non_repeating")


def test_found():
    assert module.first_non_repeating("swiss") == "w"


def test_first_char():
    assert module.first_non_repeating("python") == "p"


def test_none():
    assert module.first_non_repeating("aabbcc") is None


def test_empty():
    assert module.first_non_repeating("") is None
