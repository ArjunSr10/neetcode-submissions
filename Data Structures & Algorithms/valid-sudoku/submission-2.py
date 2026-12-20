class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m, n = len(board), len(board[0])

        # Check rows
        for row in range(m):
            duplicate = set()
            for col in range(n):
                elem = board[row][col]
                if elem == ".":
                    continue
                if elem in duplicate:
                    return False
                duplicate.add(elem)

        # Check columns
        for col in range(n):
            duplicate = set()
            for row in range(m):
                elem = board[row][col]
                if elem == ".":
                    continue
                if elem in duplicate:
                    return False
                duplicate.add(elem)

        # Check 3x3 sub-boxes
        for row in range(0, m, 3):
            for col in range(0, n, 3):
                duplicate = set()

                for i in range(row, row + 3):
                    for j in range(col, col + 3):
                        elem = board[i][j]
                        if elem == ".":
                            continue
                        if elem in duplicate:
                            return False
                        duplicate.add(elem)

        return True