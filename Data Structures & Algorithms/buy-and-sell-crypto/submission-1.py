class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = 0
        min_p = float('inf')
        for price in prices:
            if price < min_p:
                min_p = price
            if price - min_p > mp:
                mp = price - min_p
        return mp

        