class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        tracker = set()
        l = 0
        runningSum = 0
        maxSum = 0

        for r in range(len(nums)):
            currentNumber = nums[r]
            while currentNumber in tracker:
                tracker.remove(nums[l])
                runningSum-=nums[l]
                l += 1
            tracker.add(nums[r])
            if len(tracker) > k:
                tracker.remove(nums[l])
                runningSum-=nums[l]
                l += 1


            runningSum += currentNumber
            if (r - l + 1) == k:
                maxSum = max(maxSum, runningSum)

        return maxSum