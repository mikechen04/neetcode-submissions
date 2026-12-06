class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] == color or grid[r][c] != ref:
                return
            
            grid[r][c] = color
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
        
        grid = image
        m, n = len(grid), len(grid[0])
        ref = grid[sr][sc]

        dfs(sr, sc)
        grid[sr][sc] = color

        return grid