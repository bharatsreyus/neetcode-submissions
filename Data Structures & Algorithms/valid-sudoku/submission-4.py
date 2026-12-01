class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowseen = [0]*9
        colseen = [0]*9
        squareseen = [0]*9

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                val = board[r][c]
                digit = int(val) - 1
                mask = 1 << digit

                if mask & rowseen[r] :
                    return False
                if mask & colseen[c]:
                    return False
                if mask & squareseen[(r // 3)*3 + (c // 3)]:
                    return False

                rowseen[r] |= mask
                colseen[c] |= mask
                squareseen[(r // 3)*3 + (c // 3)] |= mask

        return True
