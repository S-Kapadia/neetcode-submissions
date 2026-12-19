class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        schars = {}
        tchars  = {}

        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            schars[s[i]] = schars.get(s[i], 0) + 1
            tchars[t[i]] = tchars.get(t[i], 0) + 1

        return schars == tchars
