class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid),len(grid[0])
        maxArea = 0
        directions = [[1,0], [-1,0], [0, 1], [0,-1]]
        
        def dfs(r,c, area):
            if r < 0 or c < 0 or c >= COLS or r>=ROWS or grid[r][c] == 0:
                return 0 
            grid[r][c] = 0
            area+=1
            for dr, dc in directions:
                add = dfs(r+dr, c + dc, 0)
                area+=add

            return area
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    localArea = dfs(r,c,0)
                    maxArea = max(maxArea, localArea)
        return maxArea