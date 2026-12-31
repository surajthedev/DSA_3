# You are given two 0-indexed integer arrays nums and removeQueries, both of length n. For the ith query, the element in nums at the index removeQueries[i] is removed, splitting nums into different segments.

# A segment is a contiguous sequence of positive integers in nums. A segment sum is the sum of every element in a segment.

# Return an integer array answer, of length n, where answer[i] is the maximum segment sum after applying the ith removal.

# Note: The same index will not be removed more than once.



# Example 1:

# Input: nums = [1,2,5,6,1], removeQueries = [0,3,2,4,1]
# Output: [14,7,2,2,0]
# Explanation: Using 0 to indicate a removed element, the answer is as follows:
# Query 1: Remove the 0th element, nums becomes [0,2,5,6,1] and the maximum segment sum is 14 for segment [2,5,6,1].
# Query 2: Remove the 3rd element, nums becomes [0,2,5,0,1] and the maximum segment sum is 7 for segment [2,5].
# Query 3: Remove the 2nd element, nums becomes [0,2,0,0,1] and the maximum segment sum is 2 for segment [2].
# Query 4: Remove the 4th element, nums becomes [0,2,0,0,0] and the maximum segment sum is 2 for segment [2].
# Query 5: Remove the 1st element, nums becomes [0,0,0,0,0] and the maximum segment sum is 0, since there are no segments.
# Finally, we return [14,7,2,2,0].
# Example 2:

# Input: nums = [3,2,11,1], removeQueries = [3,2,1,0]
# Output: [16,5,3,0]
# Explanation: Using 0 to indicate a removed element, the answer is as follows:
# Query 1: Remove the 3rd element, nums becomes [3,2,11,0] and the maximum segment sum is 16 for segment [3,2,11].
# Query 2: Remove the 2nd element, nums becomes [3,2,0,0] and the maximum segment sum is 5 for segment [3,2].
# Query 3: Remove the 1st element, nums becomes [3,0,0,0] and the maximum segment sum is 3 for segment [3].
# Query 4: Remove the 0th element, nums becomes [0,0,0,0] and the maximum segment sum is 0, since there are no segments.
# Finally, we return [16,5,3,0].


# Constraints:

# n == nums.length == removeQueries.length
# 1 <= n <= 105
# 1 <= nums[i] <= 109
# 0 <= removeQueries[i] < n
# All the values of removeQueries are unique.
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
    def maximumSegmentSum(self, nums: List[int], removeQueries: List[int]) -> List[int]:
        n = len(nums)
        arr = nums[:]
        ans = []

        for idx in removeQueries:
            arr[idx] = 0
            max_sum = 0
            curr_sum = 0

            for num in arr:
                if num == 0:
                    curr_sum = 0
                else:
                    curr_sum += num
                    max_sum = max(max_sum, curr_sum)

            ans.append(max_sum)

        return ans

2. Optimal Approach — Reverse + Union Find (DSU) — O(n α(n))

class Solution:
    def maximumSegmentSum(self, nums: List[int], removeQueries: List[int]) -> List[int]:
        n = len(nums)

        parent = list(range(n))
        segment_sum = [0] * n
        active = [False] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            a = find(a)
            b = find(b)

            if a != b:
                parent[b] = a
                segment_sum[a] += segment_sum[b]

        ans = [0] * n
        max_sum = 0

        for i in range(n - 1, -1, -1):
            ans[i] = max_sum

            idx = removeQueries[i]
            active[idx] = True
            segment_sum[idx] = nums[idx]

            if idx > 0 and active[idx - 1]:
                union(idx, idx - 1)

            if idx < n - 1 and active[idx + 1]:
                union(idx, idx + 1)

            root = find(idx)
            max_sum = max(max_sum, segment_sum[root])

        return ans
