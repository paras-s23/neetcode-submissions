from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        rows, cols = len(grid), len(grid[0])
        q = deque()
        time = 0
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    fresh+=1
        

        while q and fresh > 0:
            i = len(q)
            for i in range(i):
                r,c  = q.popleft()
                for dr, dc in directions:
                    ndr = r + dr
                    ndc = c + dc
                    if ndr < 0 or ndc < 0 or ndr >= rows or ndc >= cols or grid[ndr][ndc] != 1:
                        continue
                    grid[ndr][ndc] = 2
                    q.append((ndr,ndc))
                    fresh-=1
                
            time+=1
        return time if fresh == 0 else -1
                