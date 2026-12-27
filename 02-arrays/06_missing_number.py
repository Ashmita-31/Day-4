# ============================================================
# File: 06_missing_number.py
# Topic: Find the missing number in an array containing 1 to n
# ============================================================

def find_missing_number(arr):
    """
    Given an array containing numbers from 1 to n with one number missing,
    find the missing number.

    Approach:
    - Calculate the expected sum of numbers from 1 to n using formula n*(n+1)/2
    - Calculate the actual sum of the array
    - Missing number = expected sum - actual sum
    """
    n = len(arr) + 1                    # because one number is missing
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum


# Test cases
arr1 = [1, 2, 4, 5, 6]          # missing 3
arr2 = [1, 2, 3, 4, 5, 6, 8]    # missing 7

print("Missing number:", find_missing_number(arr1))
print("Missing number:", find_missing_number(arr2))


# -------------------- Practice Exercise --------------------
# Try solving the same problem using XOR (very efficient approach)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA with Python.
Explain the missing number problem using the code in 06_missing_number.py.

Also cover these points in detail:
1. Why does the formula n*(n+1)/2 work?
2. What is the time and space complexity of this approach?
3. Explain the XOR based solution step by step with example
4. What if there are multiple missing numbers?
5. Common mistakes students make in this problem
6. Give 2 similar problems
"""

*************************************************************************************************************************************************************************************************************
*************************************************************************************************************************************************************************************************************  
Topic: Find the Missing Number (`06_missing_number.py`)

 1. Why does the formula n * (n + 1) / 2 work?
The formula `n * (n + 1) / 2` is used to calculate the sum of all natural numbers from 1 to n.

For example, if n = 6:

1 + 2 + 3 + 4 + 5 + 6 = 21

Using the formula:

`6 * (6 + 1) / 2`

`6 * 7 / 2 = 21`

Therefore, the expected sum is 21.

**How does it help find a missing number?**

If one number is missing from an array, we can subtract the actual sum from the expected sum.

Formula:

`Missing Number = Expected Sum - Actual Sum`

**Example:**

Array: `[1, 2, 4, 5, 6]`

Expected Sum = 6 * 7 / 2 = 21

Actual Sum = 1 + 2 + 4 + 5 + 6 = 18

Missing Number = 21 - 18 = 3
*************************************************************************************************************************************************************************************************************
 2. What is the time and space complexity of this approach?
The missing number problem uses the mathematical sum formula to find the missing element.

**Time Complexity: O(n)**

- Calculating the length of the array takes O(1).
- Calculating the expected sum takes O(1).
- Calculating the actual sum using `sum(arr)` takes O(n).
- Subtracting the sums takes O(1).

Therefore, the overall time complexity is O(n).

**Space Complexity: O(1)**

- We use only a few variables.
- No additional array or data structure is created.
- The algorithm uses constant extra space.

| Complexity | Result |
|---|---|
| Time Complexity | O(n) |
| Space Complexity | O(1) |

**Conclusion:** The mathematical approach is efficient because it takes linear time and constant extra space.
*************************************************************************************************************************************************************************************************************
 3. Explain the XOR-based solution step by step with an example.
XOR (Exclusive OR) is a bitwise operator in Python represented by `^`.

Important XOR properties:

1. `a ^ a = 0`
2. `a ^ 0 = a`
3. XOR is commutative: `a ^ b = b ^ a`

These properties help us find the missing number without calculating the sum.

**Python Code:**

```python
def find_missing_xor(arr):
    n = len(arr) + 1

    xor_all = 0
    xor_arr = 0

    # XOR all numbers from 1 to n
    for i in range(1, n + 1):
        xor_all ^= i

    # XOR all array elements
    for num in arr:
        xor_arr ^= num

    # Duplicate numbers cancel each other
    return xor_all ^ xor_arr


arr = [1, 2, 4, 5, 6]

print("Missing Number:", find_missing_xor(arr))
```

**Output:**

```text
Missing Number: 3
```

**Step-by-Step Explanation:**

Given array: `[1, 2, 4, 5, 6]`

Expected numbers: `[1, 2, 3, 4, 5, 6]`

Step 1: XOR all numbers from 1 to 6.

`1 ^ 2 ^ 3 ^ 4 ^ 5 ^ 6`

Step 2: XOR all elements in the given array.

`1 ^ 2 ^ 4 ^ 5 ^ 6`

Step 3: XOR both results.

All matching numbers cancel each other because `a ^ a = 0`.

Only the missing number remains.

**Final Answer: 3**

**Complexity:**

- Time Complexity: O(n)
- Space Complexity: O(1)

**Conclusion:** XOR is another efficient approach to find a missing number using constant extra space.
*************************************************************************************************************************************************************************************************************
 4. What if there are multiple missing numbers?
If multiple numbers are missing from an array, the simple sum formula cannot identify each missing number individually. It only gives the sum of the missing numbers.

We can use a set to identify all missing numbers.

**Python Code:**

```python
def find_multiple_missing(arr, n):
    numbers = set(arr)
    missing = []

    for i in range(1, n + 1):
        if i not in numbers:
            missing.append(i)

    return missing


arr = [1, 3, 5, 7]
n = 7

print("Missing Numbers:", find_multiple_missing(arr, n))
```

**Output:**

```text
Missing Numbers: [2, 4, 6]
```

**Explanation:**

Expected numbers: `[1, 2, 3, 4, 5, 6, 7]`

Given array: `[1, 3, 5, 7]`

Missing numbers: `[2, 4, 6]`

**Complexity:**

- Time Complexity: O(n) average.
- Space Complexity: O(n) for the set and result list.

**Conclusion:** We can use a set to efficiently identify multiple missing numbers.
*************************************************************************************************************************************************************************************************************
 5. Common mistakes students make in this problem.
Some common mistakes while solving the missing number problem are:

1. **Incorrect Value of n:** Using `len(arr)` instead of `len(arr) + 1`, because one number is missing.

2. **Wrong Formula:** Forgetting to use `n * (n + 1) // 2` to calculate the expected sum.

3. **Incorrect Array Range:** Assuming the numbers start from 0 instead of 1.

4. **Ignoring Edge Cases:** Not checking empty arrays or arrays containing only one element.

5. **Using the Wrong XOR Range:** Forgetting to include all numbers from 1 to n.

6. **Duplicate Elements:** The basic mathematical and XOR approaches assume there are no duplicates.

7. **Multiple Missing Numbers:** Using the single missing number formula when more than one number is missing.

**Conclusion:** Always understand the problem constraints, array range and edge cases before selecting an approach.
*************************************************************************************************************************************************************************************************************
 6. Give 2 similar problems.
#### Problem 1: Find the Duplicate Number

Given an array containing n + 1 integers where each integer is between 1 and n, find the duplicate number.

**Python Code:**

```python
def find_duplicate(arr):
    seen = set()

    for num in arr:
        if num in seen:
            return num

        seen.add(num)

    return -1


arr = [1, 3, 4, 2, 2]

print("Duplicate Number:", find_duplicate(arr))
```

**Output:**

```text
Duplicate Number: 2
```

**Explanation:**

The number 2 appears more than once in the array. Therefore, the duplicate number is 2.

**Time Complexity:** O(n) average.

**Space Complexity:** O(n).

#### Problem 2: Find All Numbers Disappeared in an Array

Given an array containing n integers where each integer is between 1 and n, find all numbers that are missing.

**Python Code:**

```python
def find_disappeared_numbers(arr):
    n = len(arr)
    numbers = set(arr)

    missing = []

    for i in range(1, n + 1):
        if i not in numbers:
            missing.append(i)

    return missing


arr = [4, 3, 2, 7, 8, 2, 3, 1]

print("Missing Numbers:", find_disappeared_numbers(arr))
```

**Output:**

```text
Missing Numbers: [5, 6]
```

**Explanation:**

Expected numbers: `[1, 2, 3, 4, 5, 6, 7, 8]`

Given array: `[4, 3, 2, 7, 8, 2, 3, 1]`

Missing numbers: `[5, 6]`

**Time Complexity:** O(n) average.

**Space Complexity:** O(n).

*************************************************************************************************************************************************************************************************************
*************************************************************************************************************************************************************************************************************

