# problem 1 : Brute force, Two sum

def two_sums(nums, target_num):

    for index in range(len(nums)):

        for i in range(index + 1 ,len(nums)):
            targeted_value = nums[index] + nums[i]

            if targeted_value == target_num:
                targeted_value_list = [index, i]
                return targeted_value_list

    return False

if __name__ == "__main__":
    two_sum_list = [2, 7, 11, 15]
    print(two_sums(two_sum_list, 17))