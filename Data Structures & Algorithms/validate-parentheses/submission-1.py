class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 !=0:
            return False
        pars = {'[':']', '{':'}', '(':')'}
        stack = []
        for i in range(len(s)):
            if s[i] in pars:
                stack.append(s[i])
            else:
                if not stack:
                    return False
                val = stack.pop()
                if s[i] != pars[val]:
                    return False

        return len(stack) == 0

        