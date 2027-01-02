# Given two positive integers num1 and num2, find the positive integer x such that:

# x has the same number of set bits as num2, and
# The value x XOR num1 is minimal.
# Note that XOR is the bitwise XOR operation.

# Return the integer x. The test cases are generated such that x is uniquely determined.

# The number of set bits of an integer is the number of 1's in its binary representation.



# Example 1:

# Input: num1 = 3, num2 = 5
# Output: 3
# Explanation:
# The binary representations of num1 and num2 are 0011 and 0101, respectively.
# The integer 3 has the same number of set bits as num2, and the value 3 XOR 3 = 0 is minimal.
# Example 2:

# Input: num1 = 1, num2 = 12
# Output: 3
# Explanation:
# The binary representations of num1 and num2 are 0001 and 1100, respectively.
# The integer 3 has the same number of set bits as num2, and the value 3 XOR 1 = 2 is minimal.


# Constraints:

# 1 <= num1, num2 <= 109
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
# 1. Brute Force Approach

python


class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        target = bin(num2).count('1')
        x = 1

        while True:
            if bin(x).count('1') == target:
                return x

            x += 1


Time Complexity: O(2^k × log x) (worst case)

Space Complexity: O(log x)

2. Optimal Approach (Greedy + Bit Manipulation)

python


class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        set_bits = num2.bit_count()
        x = num1

        while x.bit_count() > set_bits:
            x &= (x - 1)

        bit = 0

        while x.bit_count() < set_bits:
            if not (x & (1 << bit)):
                x |= (1 << bit)

            bit += 1

        return x


Time Complexity: O(log(max(num1, num2)))

Space Complexity: O(1)
