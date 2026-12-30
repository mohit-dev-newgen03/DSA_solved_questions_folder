# This is the README of the brute force folder. 

**Inside it, I have saved the basic starting practice questions of DSA that are written in brute force. Right here, you will also find the optimal versions of those same questions, down below in those same files. Along with that, this README will also behave like a data history page, because if you scroll down in it, you will find clickable links to all the solved questions, which will redirect you to the file of those questions.**


### What is Runtime ?

*runtime means how many steps it takes to perform any operation? Regardless of which computer it is, how much time it took, or which language it is written in—what matters is the algorithm, values(n), and this is what matters: how many steps that operation took according to the data (values or elements)*

### Difference between O(n) and O(n²) ?

*To perform any operation, for n values it takes n steps according to n values; for that we use O(n), and here the steps increase linearly according to n values. Whereas O(n²) tells that for any n value, `n*n` O(n²) steps will be taken, and as values (data) increase, it will increase by `n*n`*


### [**problem 1** : Brute force](001_contains_duplicate.py)
#### [problem 1 pytest file](001_contains_duplicate_test.py)
#### **What is the time complexity of Contains Duplicate ?**

*The time complexity of this question is O(n²); according to data n, the steps will increase by `n*n` because there is a nested loop*

#### Optimal version 01 of Contains duplicate

*I wrote an optimal version of the "Contains Duplicate" problem, marking my initial step into hash-based data structures using a set.*
*In this first version, we can neatly convert the entire list into a set and simply compare the lengths of both to determine whether duplicates exist. This approach achieves a time complexity of O(n) without writing an explicit loop, while the space complexity is also O(n) since we store all elements of the list in the set.*


#### Optimal version 02 of Contains duplicate

*This second version is slightly different because I used a loop to enable an early exit, making the solution even faster in practice.*
*In this approach, we iterate through the list and add each element one by one into an existing set. If an element already exists in the set, the function immediately returns True, letting us know right away that the list contains duplicates. While the worst-case time and space complexities remain O(n), this approach is often faster in practice because it avoids copying the entire list upfront and terminates early as soon as a duplicate is found*


### [**problem 2 : Brute force, count accurrences**](002_count_occurences.py)
#### [problem 2 pytest file](002_count_occurences_test.py)

*Complexity Analysis*

*- **Time Complexity:** `O(n)` — The execution time grows linearly with the input size `n`. Since the loop always runs through all `n` iterations regardless of whether the target is found early or not, the best, average, and worst-case time complexities are all `O(n)`.*
*- **Space Complexity:** `O(1)` — It uses constant extra memory regardless of the input size.*


### [**problem 3 : Two sums, Brute force version**](003_two_sum.py)
#### [problem 3 pytest file](003_two_sum_test.py)
#### **What is the time complexity of Two sums ?**

*The time complexity of this question is O(n²) because there is a nested loop here, so the steps here will increase by `n*n` according to n values*

#### **Worst and best case of two sums**

*When the elements with the targeted value are closest at the start and the targeted value is found quickly, that will be the best case scenario and its complexity will be O(1)*

*And the worst case scenario will be where both elements are at the end whose combination gives the targeted value, due to which steps will increase, and here too values matter—how many `n` there are, because `n*n` steps happen, plus when a targeted value is not present in that n at all, then that will also be a worst case because here for the targeted value, every value of n will be checked in the whole n and it will go till the end, so here the steps will be `n*n`.*


### [**problem 3 : Two sums, Optimal version**](003_two_sum.py)

*In this approach, we solve the **Two Sum** problem using a dictionary (`dict`). While the brute-force solution gives us $O(n^2)$ time complexity with $O(1)$ space complexity, here we trade space to save time (**space-time trade-off**).*


*As we iterate through the list, we calculate the **complement** by subtracting the current element from the target (`target - num`).*
*We check if this complement already exists among the dictionary keys (`seen`), If it exists, we immediately retrieve its index from the dictionary and return both indices, Otherwise, we store the current number as the **key** and its index as the **value** (`seen[num] = i`).*

**Complexity Analysis**
*Time Complexity: `O(n)` — We traverse the list only once, and dictionary lookups take `O(1)` average time, **Space Complexity:** `O(n)` — In the worst case, we store up to `n` elements in the dictionary, meaning memory usage scales linearly with the input size.*