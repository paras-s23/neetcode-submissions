class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        total = sum(nums)
        left = result = 0

        for i in range(len(nums) - 1):
            left += nums[i]
            if left >= total - left:
                result += 1

        return result