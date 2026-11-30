class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(grid, r, c):
            nonlocal m, n
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] == "0":
                return 0
            grid[r][c] = "0"

            dfs(grid, r+1, c)
            dfs(grid, r-1, c)
            dfs(grid, r, c+1)
            dfs(grid, r, c-1)
        
        m, n = len(grid), len(grid[0])
        island = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1":
                    island += 1
                    dfs(grid, r, c)
                
        return island