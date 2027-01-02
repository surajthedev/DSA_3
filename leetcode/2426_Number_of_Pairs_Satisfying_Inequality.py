# You are given two 0-indexed integer arrays nums1 and nums2, each of size n, and an integer diff. Find the number of pairs (i, j) such that:

# 0 <= i < j <= n - 1 and
# nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff.
# Return the number of pairs that satisfy the conditions.



# Example 1:

# Input: nums1 = [3,2,5], nums2 = [2,2,1], diff = 1
# Output: 3
# Explanation:
# There are 3 pairs that satisfy the conditions:
# 1. i = 0, j = 1: 3 - 2 <= 2 - 2 + 1. Since i < j and 1 <= 1, this pair satisfies the conditions.
# 2. i = 0, j = 2: 3 - 5 <= 2 - 1 + 1. Since i < j and -2 <= 2, this pair satisfies the conditions.
# 3. i = 1, j = 2: 2 - 5 <= 2 - 1 + 1. Since i < j and -3 <= 2, this pair satisfies the conditions.
# Therefore, we return 3.
# Example 2:

# Input: nums1 = [3,-1], nums2 = [-2,2], diff = -1
# Output: 0
# Explanation:
# Since there does not exist any pair that satisfies the conditions, we return 0.


# Constraints:

# n == nums1.length == nums2.length
# 2 <= n <= 105
# -104 <= nums1[i], nums2[i] <= 104
# -104 <= diff <= 104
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
# 1. Brute Force Approach

python


class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        n = len(nums1)
        ans = 0

        for i in range(n):
            for j in range(i + 1, n):
                if nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff:
                    ans += 1

        return ans


Time Complexity: O(n²)

Space Complexity: O(1)

2. Optimal Approach (Merge Sort)

python


class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        arr = [a - b for a, b in zip(nums1, nums2)]

        def merge_sort(left, right):
            if left >= right:
                return 0

            mid = (left + right) // 2

            count = merge_sort(left, mid)
            count += merge_sort(mid + 1, right)

            j = mid + 1

            for i in range(left, mid + 1):
                while j <= right and arr[i] <= arr[j] + diff:
                    j += 1

                count += j - (mid + 1)

            temp = []
            i, j = left, mid + 1

            while i <= mid and j <= right:
                if arr[i] <= arr[j]:
                    temp.append(arr[i])
                    i += 1
                else:
                    temp.append(arr[j])
                    j += 1

            temp.extend(arr[i:mid + 1])
            temp.extend(arr[j:right + 1])

            arr[left:right + 1] = temp

            return count

        return merge_sort(0, len(arr) - 1)


Time Complexity: O(n log n)

Space Complexity: O(n)
