
# https://leetcode.com/problems/surrounded-regions/
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = len(board)
        cols = len(board[0])

        def dfs(i, j):
            board[i][j] = "T"

            if i > 0 and board[i - 1][j] == "O":
                dfs(i - 1, j)
            if i < rows - 1 and board[i + 1][j] == "O":
                dfs(i + 1, j)
            if j > 0 and board[i][j - 1] == "O":
                dfs(i, j - 1)
            if j < cols - 1 and board[i][j + 1] == "O":
                dfs(i, j + 1)
            
        # first mark all "O"s that touch the border
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and (i == 0 or i == rows - 1 or j == 0 or j == cols - 1):
                    dfs(i, j)

        # now mark every remaining "O" an "X"
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O":
                    board[i][j] = "X"
        
        # change all "T"s back
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "T":
                    board[i][j] = "O"
        