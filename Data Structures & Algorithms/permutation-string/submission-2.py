class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dict1 = {}
        for c in s1:
            dict1[c] = 1 + dict1.get(c, 0)
        
        need = len(dict1)
        for i in range(len(s2)):
            dict2, cur = {}, 0
            for j in range(i, len(s2)):
                dict2[s2[j]] = 1 + dict2.get(s2[j],0)

                if dict2[s2[j]] > dict1.get(s2[j],0):
                    break
                elif dict2[s2[j]] == dict1[s2[j]]:
                    cur+=1
                if cur == need:
                    return True
        return False