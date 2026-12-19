class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1
        lowest = nums[right]
        while left <= right:
            med = (right + left) //2
            if nums[med] == lowest:
                return lowest
            elif nums[med] < lowest:
                lowest = nums[med]
                right = med-1
            else:
                left = med+1
        return lowest
