class Solution:
    # time complexity: O(n), n=len(nums)
    # extra space complexity: O(n), dict_num using storing element of nums
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_num = {}
        for num in nums:
            if num not in dict_num:
                dict_num[num]=1
            else:
                return True

        return False

