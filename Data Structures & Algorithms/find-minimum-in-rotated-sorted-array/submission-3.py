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
class Solution:
    # time complexity O(n), extra space O(1): n,i,j
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left,right = 0,n-1
        mid = (left+right)//2
        while mid != left and mid != right: # rotate case
            if nums[mid]< nums[left] and nums[mid] < nums[right]:
                # can't return nums[mid] immediately-> e.g. nums=[9,-5,-2,0,3]
                    if nums[left] > nums[right]:
                        right = mid
                    else:
                        left = mid     
            elif nums[mid]>nums[left] and nums[mid]>nums[right]: #mid more than broder
                if nums[left]<nums[right]:
                    right = mid
                else: # nums[left]>nums[right], this problem is unique element
                    left = mid
            else: #nums[mid]>nums[left] and nums[mid]<nums[right]: # in-between (non-rotate and one element fall into this case)
                right = mid        
            mid = (left+right)//2
        if nums[left] < nums[right]: 
            return nums[left]
        else:
            return nums[right]
        

