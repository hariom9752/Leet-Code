from typing import List
from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":        # naya island mila
                    count += 1
                    grid[r][c] = "0"         # isko cross kar diya

                    queue = deque([(r, c)])
                    while queue:             # is island ka saara zameen cross karo
                        x, y = queue.popleft()
                        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == "1":
                                grid[nx][ny] = "0"
                                queue.append((nx, ny))

        return count