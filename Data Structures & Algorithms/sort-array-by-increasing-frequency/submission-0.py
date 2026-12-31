from collections import Counter

class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        count = Counter(nums)
        freq = [[] for _ in range(len(nums) + 1)]
        res = []

        for num, cnt in count.items():
            freq[cnt].append(num)

        for i in range(len(freq)):
            for num in sorted(freq[i], reverse=True):
                res.extend([num] * i)

        return res