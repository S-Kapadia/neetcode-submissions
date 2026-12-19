class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        ans = right

        while left <= right:
            med = (left + right) // 2
            if checker(med, piles) <= h:
                ans = med
                right = med - 1
            else:
                left = med + 1

        return ans



def checker(rate, piles):
    tot = 0
    for pile in piles:
        tot += (pile//rate)
        if pile % rate != 0:
            tot += 1
    return tot   