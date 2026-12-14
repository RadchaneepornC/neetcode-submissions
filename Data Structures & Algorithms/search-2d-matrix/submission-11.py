# SearchMatrix (Medium)
#=======================================================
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

# ========================================================
#   - Time: O(m·n). Flattening touches every element, and the search is a linear scan.
#   - Space: O(m·n). concat_element is a full copy of the matrix, so it isn't O(1).
# You are given an m x n 2-D integer array matrix and an integer target.

# Each row in matrix is sorted in non-decreasing order.
# The first integer of every row is greater than the last integer of the previous row.
# Return true if target exists within matrix or false otherwise.
# class Solution:
#     # time complexity: O(m+n) m = len(matrix), n=len(matrix[0]), this is because 
#     # extra space: O(1), i,j,m,n, moves i down one row (i += 1), which can happen at most m times,

#     def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
#         # 'The first integer of every row is greater than the last integer of the previous row'. This means the entire 2D matrix can be viewed as a single, contiguous sorted 1D array.
#         m, n = len(matrix), len(matrix[0]) #row, column
#         concat_element = []
#         for i in matrix:
#             concat_element.extend(i)
#         for j in concat_element:
#             if j==target:
#                 return True
#         return False
# ====================================================
# Each row in matrix is sorted in non-decreasing order.
# The first integer of every row is greater than the last integer of the previous row.
# Return true if target exists within matrix or false otherwise.
# m == matrix.length, n == matrix[i].length, 1 <= m, n <= 100, -10000 <= matrix[i][j], target <= 10000
# class Solution:
#     # time complexity: O(m+n) m = len(matrix), n=len(matrix[0]), this is because 
#     # extra space: O(1), i,j,m,n, moves i down one row (i += 1), which can happen at most m times,
#     def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
#         # 'The first integer of every row is greater than the last integer of the previous row'. This means the entire 2D matrix can be viewed as a single, contiguous sorted 1D array.     
#         # [1,3,5,7,10,11,16,20,23,30,34,60]
#         # [0,1,2,3, 4, 5, 6, 7, 8, 9, 10,11]
#         concat = []
#         for i in matrix:
#             concat.extend(i)
     
#         left = 0
#         right = len(concat)-1
#         while left < right:
#             mid = (left+right)//2
#             if concat[mid]<target:
#                 left = mid+1
#             elif concat[mid]>target:
#                 right = mid
#             else: # meet target
#                 return True
#         return False

# above use the binary search concept: the element to compare with the target is half of the overall
# every time goes by, so we need to compare at most O(logn) times until the element remain 1, and each time of comparison is O(1), so the time complexity is O(logn) in total
# extra space complexity is O(n), concat list, left, right, mid
        
# ===========================================================================================
# time complexity: O(log m x log n), extra space: O(1), row, column, mid
# total = (log m rows) × (log n steps per row) = O(log m · log n)
# have not reach the requirement that this problem desire which is O(log m + log n) or O(log(m*n))
# class Solution:
#     def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
#         row = len(matrix)
#         column = len(matrix[0])
#         row_left, column_left =0,0
#         row_right, column_right = row-1, column-1
#         while column_left <= column_right and row_left <= row_right: 
#             row_mid = (row_left + row_right)//2
#             column_mid = (column_left + column_right)//2
#             if matrix[row_mid][column_mid] < target:
#                 if column_mid < column-1:
#                     column_left = column_mid+1
#                 else: # column_mid = column -1
#                     row_left = row_mid+1
#                     column_left = 0
#             elif matrix[row_mid][column_mid] > target:
#                 if column_mid > 0:
#                     column_right = column_mid -1
#                 else: # column_mid =0
#                     column_right = column-1
#                     row_right = row_mid -1
#             else:
#                 return True
#         return False
 
# ========================================================================================       
# try to reach another version which is the O(log m*n) or O(log m + log n) time complexity and 
# O(1) extra space
# from hint, this method need to separate the process to find the row and column from each others
# plan: fix the column at column-1 for finding the row_mid first, then use the row_mid obtain from first step 
# to find the column from the row_mid we certainlt know that the target is stay within that row
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        column = len(matrix[0])
        left_col, left_row = 0,0
        right_col, right_row = column-1, row-1
        row_target = False
        row_target_value = 0

        # step I: find the row that the target stay in
        # this loop cost O(log m) time complexity when m=len(matrix)
        while left_row <= right_row: # need to have the equal sign since the test case can have only one row of matrix making left = right = 0, otherwise the loop don't run any round
            mid_row = (left_row + right_row)//2
            if matrix[mid_row][0] <= target <= matrix[mid_row][column-1]:
                row_target_value = mid_row
                row_target = True
                break
            elif matrix[mid_row][column-1] < target:
                # to make the decision to update the broader to mid or pass mid is about answer the question "Could mid still be the answer?"
                left_row = mid_row+1
            elif matrix[mid_row][0] > target:
                right_row = mid_row-1
          

        if row_target:
        
            # step II: bring the certain row (mid_row) from step I to find the column that the target locates
            #  this loop cost O(log n) time complexity when n=len(matrix[0])
            while left_col <= right_col: # need to have the equal sign  so the case of test case having one column of the matrix, left = right = 0
                mid_col = (left_col + right_col)//2
                if matrix[row_target_value][mid_col] > target:
                    right_col = mid_col-1
                elif matrix[row_target_value][mid_col] < target:
                    left_col = mid_col+1
                else: # matrix[row_target][mid_col] == target
                    return True

        return False
        

