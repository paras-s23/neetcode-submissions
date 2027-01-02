class Solution:
    def missingRolls(self, rolls: List[int], mean: int, n: int) -> List[int]:
        # 3 = (x+6)/4
        cSum = sum(rolls)
        target = (mean * (len(rolls) + n)) - cSum
        if target < n or target > 6 * n:
            return []
        res = []

        for num in range(6,0,-1):
            while target - num >= (n-1):
                res.append(num)
                target-=num
                n-=1
                if n == 0 and target == 0:
                    return res
        return res

