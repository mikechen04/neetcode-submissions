class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        grid = heights
        pacific, atlantic = set(), set()
        m, n = len(grid), len(grid[0])

        def dfs(r, c, curr, ocean):
            if r < 0 or r >= m or c < 0 or c >= n: # out of bounds
                return
            
            poslist = (r, c)
            if poslist in ocean:
                return

            if grid[r][c] < curr:
                return
            
            ocean.add(poslist)
            
            dfs(r+1, c, grid[r][c], ocean)
            dfs(r-1, c, grid[r][c], ocean)
            dfs(r, c+1, grid[r][c], ocean)
            dfs(r, c-1, grid[r][c], ocean)

        for r in range(m):
            dfs(r, 0, grid[r][0], pacific)
        for c in range(n):
            dfs(0, c, grid[0][c], pacific)

        for r in range(m):
            dfs(r, n-1, grid[r][n-1], atlantic)
        for c in range(n):
            dfs(m-1, c, grid[m-1][c], atlantic)
        
        return list(pacific.intersection(atlantic))
        
