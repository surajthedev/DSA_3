# You are given an array nums consisting of positive integers.

# We call a subarray of nums nice if the bitwise AND of every pair of elements that are in different positions in the subarray is equal to 0.

# Return the length of the longest nice subarray.

# A subarray is a contiguous part of an array.

# Note that subarrays of length 1 are always considered nice.



# Example 1:

# Input: nums = [1,3,8,48,10]
# Output: 3
# Explanation: The longest nice subarray is [3,8,48]. This subarray satisfies the conditions:
# - 3 AND 8 = 0.
# - 3 AND 48 = 0.
# - 8 AND 48 = 0.
# It can be proven that no longer nice subarray can be obtained, so we return 3.
# Example 2:

# Input: nums = [3,1,5,11,13]
# Output: 1
# Explanation: The length of the longest nice subarray is 1. Any subarray of length 1 can be chosen.


# Constraints:

# 1 <= nums.length <= 105
# 1 <= nums[i] <= 109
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
# 1. Brute Force — O(n² × 1)

python

class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1

        for i in range(n):
            mask = 0

            for j in range(i, n):
                if mask & nums[j]:
                    break

                mask |= nums[j]
                ans = max(ans, j - i + 1)

        return ans

2. Optimal Approach — Sliding Window + Bitmask — O(n)

python

class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        left = 0
        mask = 0
        ans = 0

        for right in range(len(nums)):
            while mask & nums[right]:
                mask ^= nums[left]
                left += 1

            mask |= nums[right]

            ans = max(ans, right - left + 1)

        return ans
