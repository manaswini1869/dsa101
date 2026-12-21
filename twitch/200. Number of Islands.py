## complexity O(rows*cols)

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows, cols = len(grid), len(grid[0])

        seen = set()
        count = 0

        def bfs(r, c):

            q = deque([(r, c)])
            seen.add((r, c))
            while q:
                r, c = q.popleft()
                for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and grid[nr][nc] == "1":
                        seen.add((nr, nc))
                        q.append((nr, nc))


        for r in range(rows):
            for c in range(cols):
                if (r, c) not in seen and grid[r][c] == "1":
                    count += 1
                    bfs(r, c)

        return count
