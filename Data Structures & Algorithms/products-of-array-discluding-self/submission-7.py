# productExceptSelf(Medium)
class Solution:
    # time complexity: O(n), n = len(nums), he loops run one after another, not nested, so you add them: (n − 1) + (n − 1) + n ≈ 3n, which is O(n).
    # Extra space is about 2n, which is O(n), n-1 entries for precal_left and n-1 entries for precal_right
    # this solution I spent time a lot on the algorithm thinking and also the precal_right index range 
    # e.g. nums = [1,2,4,6] --> output:  [48,24,12,8],  precal_left = {1:1, 2:2, 3:8}, precal_right = {2:6, 1:24, 0:48} 
    # e.g. nums = [-1,0,1,2,3] --> Output: [0,-6,0,0,0], precal_left = {1:-1, 2:0, 3: 0, 4:0} precal_right = {0:0, 1:6, 2: 6, 3:3}

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        precal_left = {} 
        precal_right = {} 
        result = []
        # precal_left
        for i in range(len(nums)-1): #0,1,2
            if i == 0:
                precal_left[i+1]=nums[i]
            else:
                precal_left[i+1]=precal_left[i]*nums[i]
            
        
        # precal_right
        for j in range(len(nums)-1,0,-1): #4,3,2,1
            if j == len(nums)-1:
                precal_right[j-1] = nums[j]
            else:
                precal_right[j-1] = precal_right[j]*nums[j]
        

        for k in range(len(nums)):
            result_i = 1
            if k in precal_left:
                result_i*=precal_left[k]
            if k in precal_right:
                result_i*=precal_right[k]
        
            result.append(result_i)
        
        return result


