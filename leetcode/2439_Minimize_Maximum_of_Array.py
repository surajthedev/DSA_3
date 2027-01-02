# You are given a 0-indexed array nums comprised of n non-negative integers.

# In one operation, you must:

# Choose an integer i such that 1 <= i < n and nums[i] > 0.
# Decrease nums[i] by 1.
# Increase nums[i - 1] by 1.
# Return the minimum possible value of the maximum integer of nums after performing any number of operations.



# Example 1:

# Input: nums = [3,7,1,6]
# Output: 5
# Explanation:
# One set of optimal operations is as follows:
# 1. Choose i = 1, and nums becomes [4,6,1,6].
# 2. Choose i = 3, and nums becomes [4,6,2,5].
# 3. Choose i = 1, and nums becomes [5,5,2,5].
# The maximum integer of nums is 5. It can be shown that the maximum number cannot be less than 5.
# Therefore, we return 5.
# Example 2:

# Input: nums = [10,1]
# Output: 10
# Explanation:
# It is optimal to leave nums as is, and since 10 is the maximum value, we return 10.


# Constraints:

# n == nums.length
# 2 <= n <= 105
# 0 <= nums[i] <= 109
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
# 1. Brute Force Approach (Binary Search + Simulation)

python


class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        left = max(nums)
        right = sum(nums)

        def can_make(target):
            arr = nums[:]

            for i in range(len(arr) - 1, 0, -1):
                if arr[i] > target:
                    extra = arr[i] - target
                    arr[i] -= extra
                    arr[i - 1] -= extra

                    if arr[i - 1] < 0:
                        return False

            return True

        while left < right:
            mid = (left + right) // 2

            if can_make(mid):
                right = mid
            else:
                left = mid + 1

        return left


Time Complexity: O(n log(sum(nums)))

Space Complexity: O(n)

2. Optimal Approach (Prefix Average)

python


class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        prefix_sum = 0
        ans = 0

        for i in range(len(nums)):
            prefix_sum += nums[i]

            avg = (prefix_sum + i) // (i + 1)

            ans = max(ans, avg)

        return ans


Time Complexity: O(n)

Space Complexity: O(1)
