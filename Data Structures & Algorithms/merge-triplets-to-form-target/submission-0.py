class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        one = target[0]
        two = target[1]
        three = target[2]

        maxA = 0 
        maxB = 0
        maxC = 0

        for a,b,c in triplets:
            if a > one or b > two or c > three:
                continue
            maxA = max(maxA, a)
            maxB = max(maxB, b)
            maxC = max(maxC, c)
        if maxA == one and maxB == two and maxC == three:
            return True
        else:
            return False