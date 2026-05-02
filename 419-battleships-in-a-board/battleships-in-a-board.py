class Solution:
    def countBattleships(self, board: List[List[str]]) -> int:
        
        rows, cols = len(board), len(board[0])

        def dfs(r, c):

            if r < 0 or c < 0 or r >= rows or c >= cols:
                return 

            if board[r][c] == ".":
                return 

            board[r][c] = "."
            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1,  c)
            dfs(r, c - 1)

        cnt = 0

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "X":
                    cnt += 1
                    dfs(i, j)

        return cnt 