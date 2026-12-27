class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return 0
            if (r,c) in visited or grid[r][c] == 0:
                return 0
            visited.add((r,c))
            size = 1
            for dr, dc in ([-1,0], [1,0], [0,-1], [0,1]):
                size += dfs(r+dr, c+dc)
            return size

        best = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = dfs(r,c)
                    best = max(best, area)
        return best


        