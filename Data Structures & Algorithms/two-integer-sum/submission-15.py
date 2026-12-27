
# TwoSum (Simple)
# Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.
# You may assume that every input has exactly one pair of indices i and j that satisfy the condition.
# Return the answer with the smaller index first.

# Constraints:
# 2 <= nums.length <= 10,000
# -10,000,000 <= nums[i] <= 10,000,000
# -10,000,000 <= target <= 10,000,000
# Only one valid answer exists.
# base solution (not use in this solution) is checking every pair with two loops
# brute force: O(n^2) time, O(1) extra space for i, j
class Solution:
    #e.g. of test case # [2,3,3] -> sum = 6
    # time complexity: O(nlogn), n = len(nums)
    # extra space: O(n), sort_nums, although left and right have O(1)
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # sort: O(nlogn)
        sort_nums = sorted(nums)
        left, right = 0, len(nums)-1
       
        # O(n-1) = O(n)
        while left<right:
            if sort_nums[left]+sort_nums[right] == target:
                # extract original index, how to handle repeated element
                # .index() is O(n), but runs only once because we return right after
                #  same value twice: start the second search after left_index, otherwise .index() returns the same position

                if sort_nums[left]==sort_nums[right]:
                    left_index = nums.index(sort_nums[left])
                    right_index = nums.index(sort_nums[right], left_index+1)
                    return [left_index, right_index]
                else:
                    # the two values are different, so each .index() finds a different position
                    left_index = nums.index(sort_nums[left])
                    right_index = nums.index(sort_nums[right])
                    # left/right follow sorted order, not original order, so compare the original indices to return the smaller first
                    if left_index < right_index:
                        return [left_index, right_index]
                    else:
                        return [right_index, left_index]

            elif sort_nums[left]+sort_nums[right] > target:
                right-=1
            else: 
                left+=1
        
# How to analyze a while loop

#   Total time = number of iterations × work per iteration. A while loop doesn't show its iteration
#   count directly, so ask: what shrinks each time, and by how much?

#   Here, it's the gap right - left:

#   1. It starts at n - 1.
#   2. Every iteration without a match does left += 1 or right -= 1, so it shrinks by exactly 1.
#   3. The loop stops when it reaches 0.

#   So there are at most n - 1 iterations, each with O(1) work: O(n). The .index() calls are O(n),
#   but they run only once, just before returning, so you add them instead of multiplying:

#   sort          O(n log n)
#   while loop    O(n)
#   .index()      O(n), once
#   total         O(n log n)       
        