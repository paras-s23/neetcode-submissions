class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        result = []
        intervals.sort()
        prevStart, prevEnd = intervals[0][0], intervals[0][1]

        for i in range(1, len(intervals)):
            if intervals[i][0] <= prevEnd:
                prevEnd = max(intervals[i][1],prevEnd)

            else:
                result.append([prevStart, prevEnd])
                prevStart = intervals[i][0]
                prevEnd = intervals[i][1]
        result.append([prevStart, prevEnd])
        
        return result