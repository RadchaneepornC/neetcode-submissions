class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
    # each number is greater than the previous one
    # no need to appear consecutively
    # O(n) time requirement
    # 0<=len(nums) <= 100,000
    # nums[i] can be large negative or large positive
    # repeated number will be counted as 1
    # [2,20,4,10,3,4,5] --> [2,3,4,4,5,10,20] -> 4
    # [0,3,2,5,4,6,1,1] --> [0,1,1,2,3,4,5,6] -> 7
    # [0,3,7,2,5,8,4,6,0,1] --> [0,0,1,2,3,4,5,6,7,8]
    # [9,1,4,7,3,-1,0,5,8,-1,6] --> [-1,-1,0,1,3,4,5,6,7,8,9] -> 7
        result_store = []
        if len(nums)==1: #[0]
            return 1
        # time complexity = O(nlogn)
        nums_sort = sorted(nums) #O(n) = nlogn
        count=0
        for i in range(1,len(nums_sort)):
            if nums_sort[i]-nums_sort[i-1]==0:
                if i==1:
                    count = 1
            elif nums_sort[i]-nums_sort[i-1]==1:
                if i==1:
                    count+=2
                else:
                    count+=1
            else:
                result_store.append(count)
                count = 1
        
        result_store.append(count)   
        
        return max(result_store)

