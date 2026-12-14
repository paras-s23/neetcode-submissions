from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)

        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1

        directions = [(1,0), (-1,0), (0,1), (0,-1),
                      (1,1), (-1,1), (1,-1), (-1,-1)]

        q = deque()
        q.append((0,0))
        grid[0][0] = 'X'

        result = 1

        while q:
            length = len(q)

            for i in range(length):
                r, c = q.popleft()

                if r == n-1 and c == n-1:
                    return result

                for dr, dc in directions:
                    ndr, ndc = r + dr, c + dc

                    if (ndr < 0 or ndc < 0 or
                        ndr >= n or ndc >= n or
                        grid[ndr][ndc] != 0):
                        continue

                    grid[ndr][ndc] = 'X'
                    q.append((ndr, ndc))

            result += 1

        return -1