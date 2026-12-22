class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        def dfs(i, runningSum):
            if runningSum > target:
                return 
            if runningSum == target:
                res.append(subset.copy())
            
            for j in range(i, len(nums)):
                subset.append(nums[j])
                runningSum+=nums[j]
                dfs(j, runningSum)

                runningSum-=nums[j]
                subset.pop()
        
        dfs(0,0)
        return res
                
        