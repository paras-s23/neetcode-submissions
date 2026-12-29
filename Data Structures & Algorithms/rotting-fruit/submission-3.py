from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        healthy = 0 
        q = deque()
        directions = [[1,0], [-1,0], [0,1], [0,-1]]
        time = 0 

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    healthy+=1
        
        while q and healthy > 0:
            length = len(q)
            for i in range(length):
                r, c = q.popleft()
                for dr, dc in directions:
                    ndr, ndc = r + dr, c + dc
                    if ndr < 0 or ndc < 0 or ndr >= ROWS or ndc >= COLS or grid[ndr][ndc] != 1:
                        continue
                    healthy-=1
                    grid[ndr][ndc] = 2 
                    q.append((ndr,ndc))
            time+=1
        return time if healthy == 0 else -1