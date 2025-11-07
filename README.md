# Problem 7 — Longest Subarray with Sum = K

##  Problem Explanation
Given an array of integers and a target sum `k`, find the **length of the longest contiguous subarray** whose elements add up exactly to `k`.

Unlike simple subarray-sum problems, we need to find **the longest** such subarray — not just any one of them.

---

###  Example 1

---

**Input:**
`arr = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]`
`k = 6`

---

**Output:** `4`

---


**Explanation:**
Several subarrays sum to 6:  
- `[1, 2, 3]` → length 3  
- `[3, 1, 1, 1]` → length **4** 
- `[1, 1, 1, 1, 2]` → length 5 (but sums to 6 only partially overlapping)

The longest valid one has **length = 4**.

---

### Example 2

---

**Input:**
`arr = [10, 5, 2, 7, 1, 9]`
`k = 15`

---

**Output:** `4`

---


**Explanation:**
Subarray `[5, 2, 7, 1]` sums to 15 and has maximum length 4.

---

##  Approach — Prefix Sum + HashMap

This problem uses a **prefix sum** technique combined with a **hash map** for efficient lookups.

---

###  Key Idea

Let `prefix_sum[i]` = sum of all elements from `arr[0]` to `arr[i]`.

To find if there’s a subarray (from `j+1` to `i`) that sums to `k`,  
we can check if there exists a previous prefix sum such that:

`prefix_sum[i] - prefix_sum[j] = k`

**Rearranged:**
`prefix_sum[j] = prefix_sum[i] - k`

So if we have already seen `(prefix_sum - k)` before,  
it means there’s a subarray ending at index `i` that sums to `k`.

---

###  Algorithm Steps

1. Initialize:
   - `prefix_sum = 0`
   - `max_len = 0`
   - `seen = {}` (hashmap to store first occurrence of prefix sums)
2. Iterate through array:
   - Add `num` to `prefix_sum`
   - If `prefix_sum == k`, update `max_len = i + 1`
   - If `(prefix_sum - k)` exists in `seen`, compute possible subarray length
   - Store prefix_sum’s first occurrence in `seen`
3. Return `max_len`

---

##  Code Implementation

```python
def longest_subarray_sum_k(array, k):
    if len(array)==0:
        return 0
    if sum(array)==k:
        return len(array)
    
    pre_sum = 0
    seen = {}
    max_len = 0
    for i, num in enumarate(array):
        pre_sum+=num
        if pres_sum == k:
            max_len = i+1
        if (pre_sum-k) in seen:
            length = i-seen[pre_sum-k]
            max_length = max(length, length)
        if pre_sum not in seen:
            seen[pre_sum] = i
    return max_length
```
---

### Test Cases

---

print(longest_subarray_sum_k([1, 2, 3, 1, 1, 1, 1, 4, 2, 3], 6))   # 4
print(longest_subarray_sum_k([10, 5, 2, 7, 1, 9], 15))             # 4
print(longest_subarray_sum_k([1, 2, 3], 3))                        # 2
print(longest_subarray_sum_k([-1, -1, 1, 1], 0))                   # 4
print(longest_subarray_sum_k([], 2))                               # 0
print(longest_subarray_sum_k([0, 0, 0], 0))                        # 3

---

---

###  Time & Space Complexity
- **Time Complexity:** O(n) → Single traversal of array
- **Space Complexity:** O(1) → Hashmap stores prefix sums

---