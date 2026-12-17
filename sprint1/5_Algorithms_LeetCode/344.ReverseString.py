# https://leetcode.com/problems/reverse-string/description/

# Решение 1
class Solution:
    def reverseString(self, s: list[str]):
        s.reverse()
        return s


# Решение 2
class Solution2:
    def reverseString(self, s: list[str]):
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
        
        return s