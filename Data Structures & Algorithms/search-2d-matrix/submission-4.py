class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        leftRow, rightRow = 0, m - 1
        leftCol, rightCol = 0, n - 1

        while leftRow <= rightRow:
            median = (leftRow + rightRow) // 2
            if target > matrix[median][n - 1]:
                leftRow = median + 1
            elif target < matrix[median][0]:
                rightRow = median - 1
            else:
                break

        if leftRow > rightRow:
            return False
        
        potentialRow = median

        while leftCol <= rightCol:
            median = (leftCol + rightCol) // 2
            if target > matrix[potentialRow][median]:
                leftCol = median + 1
            elif target < matrix[potentialRow][median]:
                rightCol = median - 1
            else:
                return True

        return False

