
# greedy: O(n^2) time complexity and O(1) extra space for i, j 
class Solution:
    #e.g. of test case # [2,3,3] -> sum = 6
    # time complexity: O(nlogn), n = len(nums)
    # extra space: O(n), sorted_nums, although left and right have O(1)
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # sort: O(nlogn)
        sort_nums = sorted(nums)
        left, right = 0, len(nums)-1
       
        
        while left<right:
            if sort_nums[left]+sort_nums[right] == target:
                # extract original index, how to handle repeated element
                # O(n)
                # right value's index is not always strictly greater than left_index, which might not be true in the original array since the left and right are worked with sorted version but we extract the index from original array which is not sorted

                if sort_nums[left]==sort_nums[right]:
                    left_index = nums.index(sort_nums[left])
                    right_index = nums.index(sort_nums[right], left_index+1)
                    return [left_index, right_index]
                else:
                    # normal array, every element is unique
                    left_index = nums.index(sort_nums[left])
                    right_index = nums.index(sort_nums[right])
                    if left_index < right_index:
                        return [left_index, right_index]
                    else:
                        return [right_index, left_index]

            elif sort_nums[left]+sort_nums[right] > target:
                right-=1
            else: 
                left+=1
        
        