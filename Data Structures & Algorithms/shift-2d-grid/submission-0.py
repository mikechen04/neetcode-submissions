class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        if k == 0:
            return grid
        
        m, n = len(grid), len(grid[0])
        res = [row[:] for row in grid]

        for r in range(m):
            for c in range(n):
                res[r][c] = 0
        
        for i in range(k): # repeating this k times
            for r in range(m):
                for c in range(n):
                    if r == m-1 and c == n-1: # if at bottom right, wraps to top left
                        res[0][0] = grid[r][c]
                    elif c != n-1:
                        res[r][c+1] = grid[r][c]
                    elif c == n-1:
                        res[r+1][0] = grid[r][c]

            grid = [row[:] for row in res]
        
        return res

