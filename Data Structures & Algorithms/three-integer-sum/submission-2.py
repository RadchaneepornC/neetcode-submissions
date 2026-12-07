# hint points: sorted array and this sub-process is two sum, but two sum II to get the result equal to -nums[i] so that it can be cancel out to equal to 0
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
    # an initial integer array is not sorted
    # edge cases: I) nums = [0,1,1] --> []
    # edge cases: II) nums = [0,0,0] --> [[0,0,0]] 
    # time complexity: O(n^2)
    # extra space complexity: O(n) for the sorted copy (not counting all_result, which holds the output)
        n = len(nums)
        nums = sorted(nums)
        all_result = {}

        for i, num in enumerate(nums):
            target = -num
            left, right = i+1, n-1  # start right after the current index i
            while left < right:
                if nums[left]+nums[right] > target:
                    right-=1
                elif nums[left]+nums[right] < target:
                    left+=1
                else:
                    # the key is a tuple ( ) instead of a list [ ]: dict keys must be hashable (immutable)
                    all_result[(num, nums[left], nums[right])]=1
                    right-=1
                    left+=1

        # convert each tuple key back into a list to match the return type List[List[int]]
        final_result = [list(triplet) for triplet in all_result]

        return final_result
        


