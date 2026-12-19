class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
       results = []
       cur_subset = []
       def dfs(i):
        if i >= len(nums):
            results.append(cur_subset.copy())
            return 
        #decision to include
        cur_subset.append(nums[i])
        dfs(i+1)
        #desicion not to include
        cur_subset.pop()
        dfs(i+1)
       dfs(0)
       return results