"""
Input: 2d grid consist of 0 -empty cell, 1 - fresh, 2 - rotten 
Output: Simulate until there is no connected fresh from sources 
Multi-Source BFS 
Iterate through entire grid
    Collect indices where rotten sources 
    Also count number of fresh fruits 

Initialize Queue from rotten sources 
While queue 
    iterate through rotten sources
        Pop the current rotten idx 
        Iterate through 4 directions 
            Check if next coord has not visited, fresh 
            Push the next indices to queue 
            Decrement fresh count 
    Increment minute 
After BFS 
Check if fresh count is not 0 
return minute
"""
from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        sources = []
        fresh = 0 
        for r in range(row):
            for c in range(col): 
                if grid[r][c] == 2: 
                    sources.append((r, c))
                if grid[r][c] == 1: 
                    fresh += 1
        
        q = deque(sources)
        minute = 0 
        visited = set() 
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while q: 
            for _ in range(len(q)): 
                r, c = q.popleft() 
                visited.add((r, c))
                for dr, dc in directions: 
                    nr, nc = r + dr, c + dc 
                    # check boundary 
                    if nr < 0 or nr >= row or nc < 0 or nc >= col: 
                        continue 
                    # check visited 
                    if (nr, nc) in visited: 
                        continue 
                    # check fresh
                    if grid[nr][nc] == 1: 
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1
            if q: 
                minute += 1
        if fresh > 0:
            return -1 
        return minute 

                

