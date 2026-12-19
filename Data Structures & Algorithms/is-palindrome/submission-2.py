class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = ''.join(filter(str.isalnum, s))
        s_lower = s.lower()
        left = 0
        right = len(s_lower)-1

        while left <= right:
            if s_lower[left] != s_lower[right]:
                return False
            left +=1
            right -= 1
        return True