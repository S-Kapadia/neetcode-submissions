class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevs = {}
        for i in range(len(nums)):
            if target - nums[i] in prevs:
                return [prevs[target-nums[i]], i]
            else:
                prevs[nums[i]] = i
        return