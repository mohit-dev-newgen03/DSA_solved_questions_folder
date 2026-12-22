# problem 2 : Brute force, count accurrences

def count_occurrences(nums, target):
    occurrences = 0

    for n in nums:
        if n == target:
            occurrences = occurrences + 1

    return occurrences

if __name__ == "__main__":
    nums_list = [1, 2, 33, 70, 45, 2, 25]
    # print(count_occurrences(nums_list, 7))