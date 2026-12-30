class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf = 0
        left = 0
        right = left
        lowest = prices[left]

        while right < len(prices):
            if prices[right]-prices[left] > maxProf:
                maxProf = prices[right] - prices[left]
            if lowest > prices[right]:
                lowest = prices[right]
                left = right
            right += 1
        return maxProf


        