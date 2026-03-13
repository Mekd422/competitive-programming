class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()

        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return 1
            
            if grid[r][c] == 0:
                return 1
            
            if (r, c) in visited:
                return 0

            visited.add((r, c))

            perim = 0
            perim += dfs(r+1, c)
            perim += dfs(r-1, c)
            perim += dfs(r, c+1)
            perim += dfs(r, c-1)

            return perim

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return dfs(r, c)