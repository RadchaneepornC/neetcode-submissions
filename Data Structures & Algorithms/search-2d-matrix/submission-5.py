# SearchMatrix (Medium)
# I) Time Complexity: O(m+n), Extra Space Complexity: O(1)
# matrix=[[1,2,4,8],[10,11,12,13],[14,20,30]]
# print(len(matrix)) # Row: 3
# print(len(matrix[0])) # Column: 4

# class Solution:
#     # time complexity: O(m+n) m = len(matrix), n=len(matrix[0]), this is because 
#     # extra space: O(1), i,j,m,n, moves i down one row (i += 1), which can happen at most m times,
#     # moves j left one column (j -= 1), which can happen at most n times.
#     def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
#         # each row is sorted in non-decreasing order 
#         m, n = len(matrix), len(matrix[0]) #row, column
#         i,j = 0,n-1
#         while i<m and j>=0: 
#             if matrix[i][j]==target:
#                 return True
#             elif matrix[i][j]<target:
#                 i+=1
#             else: #matrix[i][j]>target
#                 j-=1
#         return False

# =============================================================================
# opimized version: time complexity O(log(m*n)) and space O(1)
# You are given an m x n 2-D integer array matrix and an integer target.

# Each row in matrix is sorted in non-decreasing order.
# The first integer of every row is greater than the last integer of the previous row.
# Return true if target exists within matrix or false otherwise.
class Solution:
    # time complexity: O(m+n) m = len(matrix), n=len(matrix[0]), this is because 
    # extra space: O(1), i,j,m,n, moves i down one row (i += 1), which can happen at most m times,

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 'The first integer of every row is greater than the last integer of the previous row'. This means the entire 2D matrix can be viewed as a single, contiguous sorted 1D array.
        m, n = len(matrix), len(matrix[0]) #row, column
        concat_element = []
        for i in matrix:
            concat_element.extend(i)
        for j in concat_element:
            if j==target:
                return True
        return False

