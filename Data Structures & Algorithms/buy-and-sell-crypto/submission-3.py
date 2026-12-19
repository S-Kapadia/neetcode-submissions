class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left = 0
        right = 1
        lowest = prices[left]

        while right < len(prices):
            max_profit = max(max_profit, prices[right]-prices[left])
            if prices[right] <= lowest:
                lowest = prices[right]
                left = right
            right +=1
        return max_profit


        