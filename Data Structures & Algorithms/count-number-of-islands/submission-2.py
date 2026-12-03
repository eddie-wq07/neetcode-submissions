class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: 
            return 0

        ROWS, COLS = len(grid), len(grid[0])

        visit = set()
        islands = 0 

        def bfs(r, c): # search through all 1s connected, add to visit
            q = deque()
            q.append((r, c))
            visit.add((r, c))

            neighbours = [[1, 0], [-1, 0], [0, 1], [0, -1]]

            while q: 
                r, c = q.popleft()
                for dr, dc in neighbours: 
                    if (min(r+dr, c+dc)<0 or r+dr == ROWS or c+dc == COLS or grid[r+dr][c+dc] == "0" or (r+dr, c+dc) in visit): 
                        continue
                    q.append((r+dr, c+dc))
                    visit.add((r+dr, c+dc))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visit:
                    bfs(r, c)
                    islands += 1
        return islands
                

 

