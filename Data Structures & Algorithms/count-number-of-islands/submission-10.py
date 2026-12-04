class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        count = 0
        queue = deque()
        visit = set()

        directions = [
            [0, -1], 
            [0, 1], 
            [1, 0], 
            [-1, 0]
        ]

        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r, c): 
            visit.add((r, c))
            queue.append((r, c))
            while queue: 
                (r, c) = queue.popleft()
                for dr, dc in directions: 
                    if min(r + dr, c + dc) < 0 or r + dr == ROWS or c + dc == COLS or grid[r + dr][c + dc] == "0" or (r + dr, c + dc) in visit: 
                        continue
                    visit.add((r + dr, c + dc))
                    queue.append((r + dr, c + dc))
                
        for r in range(ROWS): 
            for c in range(COLS): 
                if (r, c) not in visit and grid[r][c] == "1": 
                    bfs(r, c)
                    count += 1
        
        return count

        



