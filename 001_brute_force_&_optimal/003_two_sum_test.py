import importlib
test = importlib.import_module("003_two_sum")


# ---------- Brute force: two_sums ----------

def test_brute_true_cases():
    assert test.two_sums([2, 7, 11, 15], 9) == [0, 1]
    assert test.two_sums([3, 2, 4], 6) == [1, 2]          # same element do baar nahi
    assert test.two_sums([1, 5, 8, 10, 13], 23) == [3, 4]  # answer aakhir me

def test_brute_no_answer_cases():
    assert test.two_sums([1, 2, 3], 100) is False
    assert test.two_sums([5], 10) is False

def test_brute_edge_cases():
    assert test.two_sums([], 5) is False
    assert test.two_sums([3, 3], 6) == [0, 1]             # duplicate values
    assert test.two_sums([-3, 4, 3, 90], 0) == [0, 2]     # negative number
    assert test.two_sums([0, 4, 3, 0], 0) == [0, 3]       # zero


# ---------- Optimal: two_sum ----------

def test_optimal_true_cases():
    assert test.two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert test.two_sum([3, 2, 4], 6) == [1, 2]
    assert test.two_sum([1, 5, 8, 10, 13], 23) == [3, 4]

def test_optimal_no_answer_cases():
    assert test.two_sum([1, 2, 3], 100) is False
    assert test.two_sum([5], 10) is False

def test_optimal_edge_cases():
    assert test.two_sum([], 5) is False
    assert test.two_sum([3, 3], 6) == [0, 1]
    assert test.two_sum([-3, 4, 3, 90], 0) == [0, 2]
    assert test.two_sum([0, 4, 3, 0], 0) == [0, 3]