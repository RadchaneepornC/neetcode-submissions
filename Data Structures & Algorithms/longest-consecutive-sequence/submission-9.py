# Medium Level
# ==============================================================================
# Attempt 1 - Sorting Method
# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#     # each number is greater than the previous one
#     # no need to appear consecutively
#     # O(n) time requirement
#     # 0<=len(nums) <= 100,000
#     # nums[i] can be large negative or large positive
#     # repeated number will be counted as 1
#     # [2,20,4,10,3,4,5] --> [2,3,4,4,5,10,20] -> 4
#     # [0,3,2,5,4,6,1,1] --> [0,1,1,2,3,4,5,6] -> 7
#     # [0,3,7,2,5,8,4,6,0,1] --> [0,0,1,2,3,4,5,6,7,8]
#     # [9,1,4,7,3,-1,0,5,8,-1,6] --> [-1,-1,0,1,3,4,5,6,7,8,9] -> 7
#         result_store = []
#         if len(nums)==1: #[0]
#             return 1
#         # time complexity = O(nlogn), extra space O(n)
#         nums_sort = sorted(nums) 
#         count=0
#         for i in range(1,len(nums_sort)):
#             if nums_sort[i]-nums_sort[i-1]==0:
#                 if i==1:
#                     count = 1
#             elif nums_sort[i]-nums_sort[i-1]==1:
#                 if i==1:
#                     count+=2
#                 else:
#                     count+=1
#             else:
#                 result_store.append(count)
#                 count = 1
        
#         result_store.append(count)   
        
#         return max(result_store)
# =========================================================================
# More effifient 
# Hash Sets Method - Hint from Solution
# Time:  O(n) - building the set is O(n); the while loop only runs from a sequence start, so each number is visited by it at most once overall -> O(n) + O(n) = O(n)
# Space: O(n) - numSet stores up to n numbers (length and longest are O(1))
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if (num - 1) not in numSet:
                length = 1
                while (num + length) in numSet:
                    length += 1
                # longest is only 0 the first time, After that, each call to max saves its result back into longest, So every comparison is "this sequence vs. the best one found so far"  
                longest = max(length, longest) 
        return longest

                





        
