class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
        

        MOD = 10**9 + 7
        memo = {}

        def dfs(r, c, movesLeft):

            if r < 0 or r >= m or c < 0 or c >= n:
                return 1

            if movesLeft == 0:
                return 0

            
            if (r, c, movesLeft) in memo:
                return memo[(r, c, movesLeft)]

            up = dfs(r - 1, c, movesLeft - 1)
            down = dfs(r + 1, c , movesLeft - 1)
            left = dfs(r, c + 1, movesLeft - 1)
            right = dfs(r, c - 1, movesLeft - 1)

            memo[(r, c, movesLeft)] = (up + down + left + right) % MOD

            return memo[(r, c, movesLeft)]

        return dfs(startRow, startColumn, maxMove)