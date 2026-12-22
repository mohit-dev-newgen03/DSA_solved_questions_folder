# problem 1 : Brute force, contains duplicate 

def contains_duplicate(duplicate_list):
    for index in range(len(duplicate_list)):   
        duplicate_number = duplicate_list[index]

        for i in range(index + 1, len(duplicate_list)):
            if duplicate_list[i] == duplicate_number:
                return True
            
    return False
               
if __name__ == "__main__":
    duplicate_num_list = [1, 2, 33, 70, 45, 2, 25]
    # print(contains_duplicate(duplicate_num_list))