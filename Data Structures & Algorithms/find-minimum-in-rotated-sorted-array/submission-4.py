# Find Minimum in Rotated Sorted Array (Medium)
# You are given an array of length n which was originally sorted in ascending order. It has now been rotated between 1 and n times. For example, the array nums = [1,2,3,4,5,6] might become:

# [3,4,5,6,1,2] if it was rotated 4 times.
# [1,2,3,4,5,6] if it was rotated 6 times.
# Notice that rotating the array 4 times moves the last four elements of the array to the beginning. Rotating the array 6 times produces the original array.

# Assuming all elements in the rotated sorted array nums are unique, return the minimum element of this array.

# A solution that runs in O(n) time is trivial, can you write an algorithm that runs in O(log n) time?

# 1 <= nums.length <= 1000
# -1000 <= nums[i] <= 1000

# class Solution:
#     # time complexity O(n), extra space O(1): n,i,j
#     def findMin(self, nums: List[int]) -> int:
#         n = len(nums)
#         i,j = 0,1
#         while i<n-1 and j<n:
#             if nums[i]<nums[j]:
#                 i+=1
#                 j+=1
#             else:
#                 return nums[j]
#         return nums[0] # non-rotate case and one element case, nums=[4,5,6,7]
# ============================================================================================
# optimized solution: to meet the time complexity O(logn)
# the rotate sorted array: there are only two case posible: 
# I) rotate the hight value more than n//2 until nums[mid]>nums[right], e.g. [3,4,5,6,1,2]
# II) did not rotate, rotate n times, or rotate less than n//2 times making nums[mid]< nums[right] e.g. [1,2,3,4,5,6], [9,-5,-2,0,3]
class Solution:
    # time complexity: O(log(n) or log₂ n), logarithmic time complexity, this is because this algorithm half of the elements
    # remain for the next step aka Binary Search algorithm, so, there are half of element for each step we need to work with
    # extra space complexity: O(1), left, right, mid
    def findMin(self, nums: List[int]) -> int:
        left,right = 0,len(nums)-1
        while left < right: 
            mid = (left+right)//2
            if nums[mid]>nums[right]: # [3,4,5,6,1,2]
                left = mid+1   
            else: #nums[mid]<nums[right]: # [1,2,3,4,5,6], [9,-5,-2,0,3]
                right = mid
        return nums[left]

# note: how come of O(logn)
# After k loops, the number of candidates left is:
#   n / 2 / 2 / 2 ... (k times) = n / 2ᵏ

#   The loop stops when 1 candidate is left:

#   n / 2ᵏ = 1
#        n = 2ᵏ
#        k = log₂ n     ← the number of loops
#  Each loop does a constant amount of work (compute mid, one if, one
#   assignment), no matter how big n is:

#   total time = (number of loops) × (work per loop)
#              =     log n         ×      O(1)
#              =  O(log n)
# when interviewing
#  Each loop removes half of the window, so after k loops
#  n / 2^k elements remain; it stops at 1 element → k = log2(n) loops,
#  each loop is O(1) work → O(log n) total.
# note: this is not two pointer since the two pointer remove one element each step, not half

 



