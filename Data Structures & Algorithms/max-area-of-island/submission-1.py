class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0 
    
        m, n = len(grid), len(grid[0])
        count, maxcount = 0, 0

        # explore 4 adjacent sides to see if theres a 1
        # if there is, increment count then turn it into 0 so its not counted again
        def dfs(r, c):
            nonlocal count
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] != 1:
                return

            count += 1
            grid[r][c] = 0

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
        
        # interate thru every square
        # if its a 1, increment the count (area)
        # else if its a 0, get the maxcount if applicable then reset count
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    count = 0
                    dfs(r, c)
                else:
                    maxcount = max(count, maxcount)
                    count = 0
        
        return max(count, maxcount)
