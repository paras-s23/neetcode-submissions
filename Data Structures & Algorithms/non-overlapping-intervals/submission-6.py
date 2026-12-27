class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res = 0

        prevStart, prevEnd = intervals[0][0], intervals[0][1]
        # [[1,2], [1,4], [2,4]]
        for i in range(1, len(intervals)):
            if intervals[i][0] < prevEnd:
                res+=1
                prevEnd = min(intervals[i][1], prevEnd)
            else:
                prevEnd = intervals[i][1]
                
        return res

