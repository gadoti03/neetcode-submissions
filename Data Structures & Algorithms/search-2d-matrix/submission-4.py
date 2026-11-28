class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        print(m,n)

        left = 0
        right = m*n-1
        mid = (left+right)//2

        while left<=right:
            row = mid // n
            col = mid % n

            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                left = mid+1
            else:
                right = mid-1

            mid = (left+right)//2

        return False