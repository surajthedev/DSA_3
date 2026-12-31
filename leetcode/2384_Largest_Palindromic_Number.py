# You are given a string num consisting of digits only.

# Return the largest palindromic integer (in the form of a string) that can be formed using digits taken from num. It should not contain leading zeroes.

# Notes:

# You do not need to use all the digits of num, but you must use at least one digit.
# The digits can be reordered.


# Example 1:

# Input: num = "444947137"
# Output: "7449447"
# Explanation:
# Use the digits "4449477" from "444947137" to form the palindromic integer "7449447".
# It can be shown that "7449447" is the largest palindromic integer that can be formed.
# Example 2:

# Input: num = "00009"
# Output: "9"
# Explanation:
# It can be shown that "9" is the largest palindromic integer that can be formed.
# Note that the integer returned should not contain leading zeroes.


# Constraints:

# 1 <= num.length <= 105
# num consists of digits.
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
# 1. Brute Force — O(n log n)

python

class Solution:
    def largestPalindromic(self, num: str) -> str:
        count = [0] * 10

        for ch in num:
            count[int(ch)] += 1

        left = ""

        for i in range(9, -1, -1):
            pairs = count[i] // 2

            if pairs > 0:
                left += str(i) * pairs

        left = left.lstrip('0')

        middle = ""

        for i in range(9, -1, -1):
            if count[i] % 2:
                middle = str(i)
                break

        if not left:
            return middle if middle else "0"

        return left + middle + left[::-1]

2. Optimal Approach — O(n)

python

class Solution:
    def largestPalindromic(self, num: str) -> str:
        count = [0] * 10

        for ch in num:
            count[int(ch)] += 1

        left = []

        for i in range(9, 0, -1):
            left.append(str(i) * (count[i] // 2))

        if left:
            left = ''.join(left)
        else:
            left = ""

        zero_pairs = count[0] // 2

        if left:
            left += "0" * zero_pairs

        middle = ""

        for i in range(9, -1, -1):
            if count[i] % 2:
                middle = str(i)
                break

        if not left:
            return middle if middle else "0"

        return left + middle + left[::-1]
