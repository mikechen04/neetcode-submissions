class Solution:
    def solve(self, board: List[List[str]]) -> None:
        grid = board
        m, n = len(grid), len(grid[0])

        def dfs(r, c):
            if r < 0 or c < 0 or r >= m or c >= n or grid[r][c] != 'O':
                return
            
            grid[r][c] = '❤️'

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for r in range(m):
            dfs(r, 0)
            dfs(r, n-1)

        for c in range(n):
            dfs(0, c)
            dfs(m-1, c)
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '❤️':
                    grid[r][c] = 'O'
                elif grid[r][c] == 'O':
                    grid[r][c] = 'X'
        