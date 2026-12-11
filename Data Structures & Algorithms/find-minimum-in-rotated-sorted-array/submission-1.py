class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        i,j = 0,1
        while i<n-1 and j<n:
            if nums[i]<nums[j]:
                i+=1
                j+=1
            else:
                return nums[j]
        return nums[0] # nums=[4,5,6,7]
