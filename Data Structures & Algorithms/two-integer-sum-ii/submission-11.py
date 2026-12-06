class Solution:
    # O(1) additional space requirement mean that only use the provide list and do everything in place
    # sort order array
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        left = 0
        right = n-1

        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left+1, right+1]
            elif numbers[left]+numbers[right]>target:
                right-=1
            
            else:
                left+=1

        
