class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_num = {}
        # time = iteration x work per round = O(n) x O(1) = O(n), n=len(nums)
        for num in nums:
            if num not in dict_num:
                dict_num[num]=1
            dict_num[num]+=1

        
        list_num = [(freq, element) for element, freq in dict_num.items()]
        top_k_freq = sorted(list_num)[-1:-k-1:-1]
        ans = [j for i,j in top_k_freq]
        return ans

