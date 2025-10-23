class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = {}
        
        if obstacleGrid[m - 1][n - 1] == 1:
             return 0

        def dfs(r, c):
            if r >= m or c >= n or obstacleGrid[r][c] == 1:
                return 0
            # Destination reached
            if r == m - 1 and c == n - 1:
                return 1
            # Memoized result
            if (r, c) in dp:
                return dp[(r, c)]

            dp[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)

            return dp[(r, c)]
            
        return dfs(0, 0)