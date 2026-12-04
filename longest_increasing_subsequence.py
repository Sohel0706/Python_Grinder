# Find the longest increasing subsequence in a list using dynamic programming
def longest_increasing_subsequence(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            print(f"i = {i}, j = {j}")
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)
                print(f"dp = {dp}")
    return max(dp)

nums = [1, 2, 3, 1, 2, 3, 4, 1, 2, 3, 4, 5, 4, 3, 1, 2]
print(longest_increasing_subsequence(nums))