#Given an integer array nums, find three numbers whose product is maximum
# and return the maximum product.


# Example 1:
# Input: nums = [3,1,4,2,5]
# Output: 60

# Example 2:
# Input: nums = [1,2,3,4]
# Output: 24

# Example 3:
# Input: nums = [-1,-2,-3]
# Output: -6


# Constraints:
# Avoid use of nested for loops
# 3 <= nums.length <= 1000
# -1000 <= nums[i] <= 1000

from itertools import combinations
input = eval(input())
combins = combinations(input, 3)
max_product = -1000
output = []
for x in combins:
    product = x[0] * x[1] * x[2]
    if product > max_product:
        max_product = product

print(max_product)