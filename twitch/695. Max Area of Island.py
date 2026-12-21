# complexity O(rows*cols)
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        from collections import deque

        ans = 0

        rows, cols = len(grid), len(grid[0])

        seen = set()

        def bfs(r, c):
            area = 0
            q = deque([(r, c)])
            seen.add((r, c))
            while q:
                r, c = q.popleft()
                area += 1
                for nr, nc in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        q.append((nr, nc))
            return area


        for r in range(rows):
            for c in range(cols):
                if (r, c) not in seen and grid[r][c] == 1:
                    area = bfs(r, c)

                    ans = max(ans, area)

        return ans
