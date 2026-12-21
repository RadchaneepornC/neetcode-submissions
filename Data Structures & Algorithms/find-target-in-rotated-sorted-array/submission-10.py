# Search in Rotated Sorted Array: Binary Search (Medium)
# thing need to beware: case of index error, making the answer near to find the algorithm 
# time complexity: O(log(n))
# extra space complexity: O(1), left and right
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # the rotated sorted array create two patterns of amount order
        # it make we don't know which direction we should move the pointer
        # but to find at least the one of sorted side, and let's check whether the target 
        # is in that side, if yes, move the pointer to find the target in that side
        # otherwise, move to another direction
        if len(nums)==1:
            if nums[0] == target:
                return 0 #index 0
            else:
                return -1
        left, right = 0, len(nums)-1
        while left >= 0 and right < len(nums) and left<right:
            mid = (left + right)//2
            if nums[mid] == target:
                return mid
            if nums[left]<=nums[mid]: #sort is on the left
                if nums[left]<=target<nums[mid]:
                    right = mid-1
                else:
                    left = mid+1
            else: # sort is on the right
                if nums[mid]<target<=nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        if nums[left] == target:
            return left 
        elif nums[right] == target:
            return right
        else:
            return -1

        

            