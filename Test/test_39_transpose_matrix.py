import importlib

module = importlib.import_module("39_transpose_matrix")


def test_rectangular():
    assert module.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]


def test_square():
    assert module.transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]


def test_single_row():
    assert module.transpose([[1, 2, 3]]) == [[1], [2], [3]]


def test_empty():
    assert module.transpose([]) == []
