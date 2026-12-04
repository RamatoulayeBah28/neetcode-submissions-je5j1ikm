from collections import deque 

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # 1 is land
        # 0 is water
        # input: a 2D grid
        # output: integer num of islands 

        # check that the grid is not empty
        if not grid:
            return 0

        # initialize grid boundaries
        rows = len(grid)
        cols = len(grid[0])

        # initialize set visited
        visited = set()

        islands = 0
        # define directions
        directions = [[-1,0], [1,0],[0,1], [0,-1]]

        # define bfs
        def bfs(r, c):
            # initialize a queue
            q = deque()
            grid[r][c] = "0"
            # add cell to queue
            q.append((r,c))
          
            # loop through directions
            while q:
                row, col = q.popleft()
                # store the calculation directly in a var
                for dr, dc in directions:
                    nr, nc = dr + row, dc + col
                # check bounds and not already in visited and if it's a one
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == "0"):
                        continue
                    # mark cell visited
                    q.append((nr, nc))
                    grid[nr][nc] = "0"

        # loop through grid
        for r in range(rows):
            for c in range(cols):
            # if current cell = 1
                if grid[r][c] == '1':
                    # bfs()
                    bfs(r, c)
                    islands +=1

        # return islands 
        return islands       