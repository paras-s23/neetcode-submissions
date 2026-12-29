class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dict1 = {}
        for c in s1:
            dict1[c] = 1 + dict1.get(c,0)
        l = 0
        dict2 = {}
        for r in range(len(s2)):
            dict2[s2[r]] = 1 + dict2.get(s2[r],0)
            while dict2[s2[r]] > dict1.get(s2[r], 0):
                dict2[s2[l]]-=1
                l+=1
            if (r-l+1) == len(s1):
                return True

        return False