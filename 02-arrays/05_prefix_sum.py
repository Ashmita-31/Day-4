# ============================================================
# File: 05_prefix_sum.py
# Topic: Prefix Sum technique
# ============================================================

def prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n
    prefix[0] = arr[0]

    for i in range(1, n):
        prefix[i] = prefix[i-1] + arr[i]

    return prefix

arr = [2, 4, 6, 8, 10]
print("Array:", arr)
print("Prefix:", prefix_sum(arr))

# Now range sum becomes fast
# sum from index 1 to 3 = prefix[3] - prefix[0]


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the prefix sum technique in very simple language using the code in 05_prefix_sum.py.

Also explain:
1. Why do we create a prefix array?
2. How to find sum of any range using prefix array?
3. Time complexity of building prefix array vs calculating sum every time
4. Give 3 real DSA problems that use prefix sum
5. Common mistakes while implementing prefix sum
"""
**************************************************************************************************************************************************************************************************************
**************************************************************************************************************************************************************************************************************  
Topic: Prefix Sum Technique (`05_prefix_sum.py`)

 1. Explain the prefix sum technique in very simple language using the code in `05_prefix_sum.py`.
Prefix Sum is a technique used to calculate the sum of elements in an array efficiently.

Instead of calculating the sum again and again, we create a new array called the prefix array. Each element in the prefix array stores the sum of all previous elements, including the current element.

**Python Code:**

```python
def prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n

    prefix[0] = arr[0]

    for i in range(1, n):
        prefix[i] = prefix[i-1] + arr[i]

    return prefix


arr = [2, 4, 6, 8, 10]

print("Array:", arr)
print("Prefix:", prefix_sum(arr))
```

**Output:**

```text
Array: [2, 4, 6, 8, 10]
Prefix: [2, 6, 12, 20, 30]
```

**Step-by-Step Explanation:**

1. First, create an array containing five elements.
2. Find the length of the original array using `len(arr)`.
3. Create a new prefix array filled with zeros.
4. Store the first element of the original array in `prefix[0]`.
5. Use a for loop to calculate the remaining prefix sums.
6. Add the previous prefix sum to the current array element.
7. Return the completed prefix array.

**Example:**

Original Array: `[2, 4, 6, 8, 10]`

Prefix Array: `[2, 6, 12, 20, 30]`

Explanation:

- 2 = 2
- 2 + 4 = 6
- 2 + 4 + 6 = 12
- 2 + 4 + 6 + 8 = 20
- 2 + 4 + 6 + 8 + 10 = 30

Therefore, the prefix array is `[2, 6, 12, 20, 30]`.
**************************************************************************************************************************************************************************************************************
2. Why do we create a prefix array?
We create a prefix array to calculate the sum of any range of elements quickly without repeatedly adding all the elements.

**Advantages:**

1. Reduces repeated calculations.
2. Makes range sum queries faster.
3. Saves execution time when multiple sum queries are performed.
4. Helps solve many array-based DSA problems efficiently.

**Example:**

```python
arr = [2, 4, 6, 8, 10]

prefix = [2, 6, 12, 20, 30]
```

If we want the sum of the first four elements, we can directly access `prefix[3]`.

```python
print(prefix[3])
```

**Output:**

```text
20
```

**Conclusion:** A prefix array stores cumulative sums and helps us answer range sum queries efficiently.
**************************************************************************************************************************************************************************************************************
3. How to find the sum of any range using a prefix array?
We can find the sum of a range using the prefix sum array by subtracting the prefix sum before the starting index from the prefix sum at the ending index.

**Formula:**

For a range from index `L` to index `R`:

```text
Range Sum = prefix[R] - prefix[L-1]
```

If `L = 0`, then:

```text
Range Sum = prefix[R]
```

**Python Code:**

```python
def prefix_sum(arr):
    prefix = [0] * len(arr)

    if not arr:
        return prefix

    prefix[0] = arr[0]

    for i in range(1, len(arr)):
        prefix[i] = prefix[i-1] + arr[i]

    return prefix


def range_sum(prefix, left, right):
    if left == 0:
        return prefix[right]

    return prefix[right] - prefix[left-1]


arr = [2, 4, 6, 8, 10]

prefix = prefix_sum(arr)

print("Range Sum:", range_sum(prefix, 1, 3))
```

**Output:**

```text
Range Sum: 18
```

**Explanation:**

Original Array: `[2, 4, 6, 8, 10]`

Prefix Array: `[2, 6, 12, 20, 30]`

We need the sum from index 1 to index 3.

Elements: `4 + 6 + 8 = 18`

Using the formula:

`prefix[3] - prefix[0]`

`20 - 2 = 18`

Therefore, the range sum is 18.
**************************************************************************************************************************************************************************************************************
4. Time complexity of building a prefix array vs calculating sum every time.
There are two approaches to calculate the sum of a range.

**Method 1: Calculating Sum Every Time**

```python
arr = [2, 4, 6, 8, 10]

total = sum(arr[1:4])

print(total)
```

- We calculate the sum whenever a query is given.
- Each query may require visiting multiple elements.
- Time complexity per query is O(n) in the worst case.

**Method 2: Using Prefix Sum**

```python
arr = [2, 4, 6, 8, 10]

prefix = [2, 6, 12, 20, 30]

result = prefix[3] - prefix[0]

print(result)
```

- First, we build the prefix array.
- Then we use subtraction to find the range sum.
- Each range sum query takes O(1) time.

**Comparison:**

| Operation | Calculate Every Time | Prefix Sum |
|---|---|---|
| Preprocessing | O(1) | O(n) |
| One Range Query | O(n) | O(1) |
| Multiple Queries | O(q × n) | O(n + q) |
| Extra Space | O(1) | O(n) |

Here:
- `n` = number of array elements.
- `q` = number of range sum queries.

**Conclusion:** Prefix Sum is more efficient when multiple range sum queries are performed because it reduces each query to O(1) time after O(n) preprocessing.
**************************************************************************************************************************************************************************************************************
 5. Give 3 real DSA problems that use prefix sum.
#### Problem 1: Range Sum Query

Find the sum of elements between two given indexes.

```python
def range_sum(arr, left, right):
    prefix = [0] * len(arr)

    prefix[0] = arr[0]

    for i in range(1, len(arr)):
        prefix[i] = prefix[i-1] + arr[i]

    if left == 0:
        return prefix[right]

    return prefix[right] - prefix[left-1]


arr = [1, 2, 3, 4, 5]

print(range_sum(arr, 1, 3))
```

**Output:**

```text
9
```

Explanation: The sum of elements at indexes 1 to 3 is 2 + 3 + 4 = 9.

#### Problem 2: Find the Equilibrium Index

An equilibrium index is an index where the sum of elements on the left side equals the sum of elements on the right side.

```python
def equilibrium_index(arr):
    total = sum(arr)
    left_sum = 0

    for i in range(len(arr)):
        right_sum = total - left_sum - arr[i]

        if left_sum == right_sum:
            return i

        left_sum += arr[i]

    return -1


arr = [1, 3, 5, 2, 2]

print(equilibrium_index(arr))
```

**Output:**

```text
2
```

Explanation: At index 2, the left sum is 1 + 3 = 4 and the right sum is 2 + 2 = 4.

#### Problem 3: Find Subarray Sum Equal to Target

Find whether a continuous subarray has a sum equal to the given target.

```python
def subarray_sum(arr, target):
    prefix_sum = 0
    seen = {0}

    for num in arr:
        prefix_sum += num

        if prefix_sum - target in seen:
            return True

        seen.add(prefix_sum)

    return False


arr = [1, 2, 3, 4, 5]
target = 9

print(subarray_sum(arr, target))
```

**Output:**

```text
True
```

Explanation: The continuous subarray `[2, 3, 4]` has a sum of 9.

**Note:** This prefix-sum and set approach works with positive, negative and zero values.
**************************************************************************************************************************************************************************************************************
6. What are the common mistakes while implementing prefix sum?
Some common mistakes while implementing the prefix sum technique are:

1. **Incorrect Initialization:** Forgetting to initialize `prefix[0]` with the first array element.

2. **Wrong Loop Starting Index:** Starting the loop from 0 instead of 1 when using the given initialization.

3. **Incorrect Formula:** Using the wrong formula for calculating range sums.

4. **Index Errors:** Accessing indexes outside the array boundaries.

5. **Empty Array:** Not checking whether the array is empty before accessing `arr[0]`.

6. **Off-by-One Errors:** Confusing zero-based indexing with the actual position of elements.

7. **Incorrect Updates:** Forgetting that changing the original array can make the existing prefix array outdated.

**Conclusion:** Correct initialization, indexing and range sum formulas are important to avoid errors when implementing prefix sum.

**************************************************************************************************************************************************************************************************************
**************************************************************************************************************************************************************************************************************
