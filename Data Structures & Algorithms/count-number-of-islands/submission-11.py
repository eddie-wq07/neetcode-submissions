class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        count = 0
        visit = set()

        directions = [
            [0, -1], 
            [0, 1], 
            [1, 0], 
            [-1, 0]
        ]

        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c): 
            if (
                min(r, c) < 0 
                or r == ROWS 
                or c == COLS 
                or grid[r][c] == "0" 
                or (r, c) in visit
            ):
                return

            visit.add((r, c))

            for dr, dc in directions: 
                dfs(r + dr, c + dc)
                
        for r in range(ROWS): 
            for c in range(COLS): 
                if (r, c) not in visit and grid[r][c] == "1": 
                    dfs(r, c)
                    count += 1
        
        return count

        



