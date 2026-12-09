class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # each row is sorted in non-decreasing order 
        m, n = len(matrix), len(matrix[0]) #row, column
        i,j = 0,n-1
        while i<m and j>=0: 
            if matrix[i][j]==target:
                return True
            elif matrix[i][j]<target:
                i+=1
            else: #matrix[i][j]>target
                j-=1
        return False

