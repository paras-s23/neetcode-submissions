class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []
        def dfs(subset):

            if len(subset) >= len(nums):
                results.append(subset.copy())
                return
            
            for i in range(len(nums)):
                if nums[i] in subset:
                    continue
                subset.append(nums[i])
                dfs(subset)
                subset.pop()
        
        dfs([])
        return results

