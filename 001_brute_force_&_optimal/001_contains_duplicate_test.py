import importlib
test = importlib.import_module("001_contains_duplicate")

def test_true_cases():
    assert test.contains_duplicate([1, 20, 99, 23, 2, 2, 0]) == True
    assert test.contains_duplicate([0, 12, 0, 34]) == True

def test_false_cases():
    assert test.contains_duplicate([7, 8, 9, 10, 11]) == False
    assert test.contains_duplicate([0, 1, 4, 10, 99]) == False

def test_edge_cases():
    assert test.contains_duplicate([]) == False
    assert test.contains_duplicate([0]) == False
    assert test.contains_duplicate("") == False