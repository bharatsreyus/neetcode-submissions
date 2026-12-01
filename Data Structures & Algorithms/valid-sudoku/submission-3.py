class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowcheck = defaultdict(set)
        colcheck = defaultdict(set)
        squarecheck = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rowcheck[r] or
                    board[r][c] in colcheck[c] or
                    board[r][c] in squarecheck[(r//3,c//3)]) :
                    # print(board[r][c])
                    # print(rowcheck)
                    # print(colcheck)
                    # print(squarecheck)
                    return False
                rowcheck[r].add(board[r][c])
                colcheck[c].add(board[r][c])
                squarecheck[(r//3,c//3)].add(board[r][c])

        return True