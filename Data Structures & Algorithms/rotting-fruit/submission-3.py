class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        rotten_oranges = []
        oranges, mins = 0, 0
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        """
        this loop will grab the amount of (fresh) oranges in the grid
        """
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    oranges += 1
                elif grid[r][c] == 2:
                    rotten_oranges.append([r, c])
        
        queue = deque(rotten_oranges)
        while queue and oranges > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nr >= m or nc < 0 or nc >= n or grid[nr][nc] != 1:
                        continue
                    else:
                        queue.append([nr, nc])
                        grid[nr][nc] = 2
                        oranges -= 1
            mins += 1
        
        """
        if we rotted all oranges, return the minutes it took
        else: return -1
        """
        return mins if oranges == 0 else -1
                
        