class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int: 
        def bfs(grid, r, c, visit): 
            queue = deque()
            ROWS, COLS = len(grid), len(grid[0])

            if grid[0][0] == 1: 
                return -1

            visit.add((r, c,))
            queue.append((r, c))

            neighbours = [[0, 1], 
                        [0, -1], 
                        [1, 0], 
                        [-1, 0]]

            length = 0

            while len(queue) > 0: 
                for i in range(len(queue)): 
                    r, c = queue.popleft()
                    if r == ROWS - 1 and c == COLS - 1: 
                        return length

                    for dr, dc in neighbours: 
                        if (min(r + dr, c + dc) < 0 or r + dr == ROWS or c + dc == COLS or (r + dr, c + dc) in visit or grid[r + dr][c + dc] == 1):
                            continue
                        queue.append((r + dr, c + dc))
                        visit.add((r + dr, c + dc))

                length += 1
            
            return -1
                
        return bfs(grid, 0, 0, set())







