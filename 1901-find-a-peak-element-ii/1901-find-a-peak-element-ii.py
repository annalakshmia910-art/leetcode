class Solution:
    def findPeakGrid(self, mat):
        rows = len(mat)
        cols = len(mat[0])

        left = 0
        right = cols - 1

        while left <= right:
            mid = (left + right) // 2

            row = max(range(rows), key=lambda r: mat[r][mid])

            left_val = mat[row][mid - 1] if mid > 0 else -1
            right_val = mat[row][mid + 1] if mid < cols - 1 else -1

            if mat[row][mid] > left_val and mat[row][mid] > right_val:
                return [row, mid]

            elif mat[row][mid] < left_val:
                right = mid - 1

            else:
                left = mid + 1

        return [-1, -1]