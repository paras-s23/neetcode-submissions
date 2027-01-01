class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        l = 0
        running = 0
        prev = 0
        result = 0

        for r in range(len(nums)):
            running = running + ((r-l) * (nums[r] - prev))
            print(running)
            while running > k:
                running = running - (nums[r] - nums[l])
                l+=1
            prev = nums[r]
            result = max(result, r-l+1)
        return result