# We call a positive integer special if all of its digits are distinct.

# Given a positive integer n, return the number of special integers that belong to the interval [1, n].



# Example 1:

# Input: n = 20
# Output: 19
# Explanation: All the integers from 1 to 20, except 11, are special. Thus, there are 19 special integers.
# Example 2:

# Input: n = 5
# Output: 5
# Explanation: All the integers from 1 to 5 are special.
# Example 3:

# Input: n = 135
# Output: 110
# Explanation: There are 110 integers from 1 to 135 that are special.
# Some of the integers that are not special are: 22, 114, and 131.


# Constraints:

# 1 <= n <= 2 * 109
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
# 1. Brute Force (Python)

python

class Solution:
    def countSpecialNumbers(self, n: int) -> int:
        ans = 0

        for num in range(1, n + 1):
            s = str(num)

            if len(set(s)) == len(s):
                ans += 1

        return ans

2. Optimal Approach (Python) — Digit DP

python

class Solution:
    def countSpecialNumbers(self, n: int) -> int:
        digits = str(n)
        m = len(digits)

        def dfs(pos, mask, tight, started):
            if pos == m:
                return 1 if started else 0

            ans = 0
            limit = int(digits[pos]) if tight else 9

            for d in range(limit + 1):
                new_tight = tight and (d == limit)

                if not started and d == 0:
                    ans += dfs(pos + 1, mask, new_tight, False)

                elif not (mask & (1 << d)):
                    ans += dfs(
                        pos + 1,
                        mask | (1 << d),
                        new_tight,
                        True
                    )

            return ans

        return dfs(0, 0, True, False)
