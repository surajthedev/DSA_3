# Given an integer array nums, return the most frequent even element.

# If there is a tie, return the smallest one. If there is no such element, return -1.



# Example 1:

# Input: nums = [0,1,2,2,4,4,1]
# Output: 2
# Explanation:
# The even elements are 0, 2, and 4. Of these, 2 and 4 appear the most.
# We return the smallest one, which is 2.
# Example 2:

# Input: nums = [4,4,4,9,2,4]
# Output: 4
# Explanation: 4 is the even element appears the most.
# Example 3:

# Input: nums = [29,47,21,41,13,37,25,7]
# Output: -1
# Explanation: There is no even element.


# Constraints:

# 1 <= nums.length <= 2000
# 0 <= nums[i] <= 105
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# 1. Brute Force — O(n²)

python

class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        ans = -1
        max_count = 0

        for num in nums:
            if num % 2 == 0:
                count = nums.count(num)

                if count > max_count or (count == max_count and (ans == -1 or num < ans)):
                    max_count = count
                    ans = num

        return ans

2. Optimal Approach — HashMap — O(n)

python

class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        count = {}

        for num in nums:
            if num % 2 == 0:
                count[num] = count.get(num, 0) + 1

        if not count:
            return -1

        return min(count, key=lambda x: (-count[x], x))
