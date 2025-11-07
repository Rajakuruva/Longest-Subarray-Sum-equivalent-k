# Problem 7 — Longest Subarray with Sum = K

def lonest_subarray(array, k):
    if len(array)<0:
        return 0
    if sum(array) == k:
        return len(array)
    
    pre_sum = 0
    seen = {}
    max_len = 0
    for i, num in enumerate(array):
        pre_sum+=num
        if pre_sum == k:
            max_len = i+1
        if (pre_sum-k) in seen:
            length = i - seen[pre_sum-k]
            max_len = max(length, max_len)
        if pre_sum not in seen:
            seen[pre_sum] = i
    
    return max_len


user_arr_1 = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]
user_arr_2 = []
user_arr_3 = [1, -2, -3, 1, -1, 1, -1, 4, 0, 3]
user_arr_4 = [0, 0, 0]
user_arr_5 = [1, 2, 3, 4]
user_arr_6 = [1, 2, 3]


print("Case1: Longest sub array with sum K: ", lonest_subarray(user_arr_1, k=6))
print("Case2: Longest sub array with sum K: ", lonest_subarray(user_arr_2, k=2))
print("Case3: Longest sub array with sum K: ", lonest_subarray(user_arr_3, k=-5))
print("Case4: Longest sub array with sum K: ", lonest_subarray(user_arr_4, k=0))
print("Case5: Longest sub array with sum K: ", lonest_subarray(user_arr_5, k=10))
print("Case6: Longest sub array with sum K: ", lonest_subarray(user_arr_6, k=8))
