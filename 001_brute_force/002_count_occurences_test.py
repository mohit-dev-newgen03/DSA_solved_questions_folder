import importlib
test = importlib.import_module("002_count_occurences")

def test_true_cases():
    assert test.count_occurences([1, 20, 99, 23, 2, 2, 0], 2) == 2
    assert test.count_occurences([7, 2, 7, 7, 45, 70, 25], 7) == 7
    assert test.count_occurences([0, 12, 0, 34], 0) == 2

def test_0_cases():
    assert test.count_occurences([7, 8, 9, 10, 11], 0) == 0
    assert test.count_occurences([0, 1, 4, 10, 99], 2) == 0

def test_edge_cases(): 
    assert test.count_occurences([0], 2) == 0
    assert test.count_occurences("", 1) == 0