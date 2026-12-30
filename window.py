def max_sum(nums, k):
    if len(nums) < k:
        return 0
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window = window + nums[i] - nums[i - k]
        if window > best:
            best = window
    return best


print(max_sum([2, 1, 5, 1, 3, 2], 3))
print(max_sum([1, 2], 3))
print(max_sum([4], 1))
