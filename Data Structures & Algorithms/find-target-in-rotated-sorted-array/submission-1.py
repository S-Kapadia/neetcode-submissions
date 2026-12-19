class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:          
            med = (left + right) // 2
            if nums[med] > nums[right]:
                left = med + 1
            else:
                right = med          
        pivot = left

        if target <= nums[len(nums)-1]:
            return second(nums, pivot, len(nums)-1, target)
        else:
            return second(nums, 0, pivot-1, target)

        

def second(nums, left, right, target):
    while left <= right:
        med = (left + right)//2
        if nums[med] == target:
            return med
        elif nums[med] > target:
            right = med - 1
        else:
            left = med + 1
    return -1