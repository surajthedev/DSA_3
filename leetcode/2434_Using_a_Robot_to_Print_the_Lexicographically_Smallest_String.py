# You are given a string s and a robot that currently holds an empty string t. Apply one of the following operations until s and t are both empty:

# Remove the first character of a string s and give it to the robot. The robot will append this character to the string t.
# Remove the last character of a string t and give it to the robot. The robot will write this character on paper.
# Return the lexicographically smallest string that can be written on the paper.



# Example 1:

# Input: s = "zza"
# Output: "azz"
# Explanation: Let p denote the written string.
# Initially p="", s="zza", t="".
# Perform first operation three times p="", s="", t="zza".
# Perform second operation three times p="azz", s="", t="".
# Example 2:

# Input: s = "bac"
# Output: "abc"
# Explanation: Let p denote the written string.
# Perform first operation twice p="", s="c", t="ba".
# Perform second operation twice p="ab", s="c", t="".
# Perform first operation p="ab", s="", t="c".
# Perform second operation p="abc", s="", t="".
# Example 3:

# Input: s = "bdda"
# Output: "addb"
# Explanation: Let p denote the written string.
# Initially p="", s="bdda", t="".
# Perform first operation four times p="", s="", t="bdda".
# Perform second operation four times p="addb", s="", t="".


# Constraints:

# 1 <= s.length <= 105
# s consists of only English lowercase letters.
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
# 1. Brute Force Approach (Greedy Simulation)

python


class Solution:
    def robotWithString(self, s: str) -> str:
        stack = []
        ans = []

        while s or stack:
            if not stack:
                stack.append(s[0])
                s = s[1:]

            elif not s:
                ans.append(stack.pop())

            elif stack[-1] <= min(s):
                ans.append(stack.pop())

            else:
                stack.append(s[0])
                s = s[1:]

        return ''.join(ans)


Time Complexity: O(n²)

Space Complexity: O(n)

2. Optimal Approach (Stack + Suffix Minimum)

python


class Solution:
    def robotWithString(self, s: str) -> str:
        n = len(s)

        suffix_min = [''] * n
        suffix_min[-1] = s[-1]

        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(s[i], suffix_min[i + 1])

        stack = []
        ans = []

        for i in range(n):
            stack.append(s[i])

            while stack and (i == n - 1 or stack[-1] <= suffix_min[i + 1]):
                ans.append(stack.pop())

        return ''.join(ans)


Time Complexity: O(n)

Space Complexity: O(n)
