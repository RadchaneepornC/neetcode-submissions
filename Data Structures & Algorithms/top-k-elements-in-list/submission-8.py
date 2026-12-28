# Top K Frequent Elements (Medium)
# Given an integer array nums and an integer k, return the k most frequent elements within the array.
# The input may be unsorted. The answer is guaranteed to be unique.
# You may return the output in any order.

# Constraints:
# 1 <= nums.length <= 10^4.
# -1000 <= nums[i] <= 1000
# 1 <= k <= number of distinct elements in nums.
class Solution:
    # Let u be the number of unique elements (u ≤ n)
    #- Time: O(n + u log u), worst case O(n log n) when all elements are unique
    #- Extra space: O(u), worst case O(n), excluding the output
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # Step I) Counting loop, Time O(n) average, O(u) extra space for the dict
        dict_num = {}
        # time = iteration x work per round = O(n) x O(1) = O(n), n=len(nums)
        for num in nums:
            if num not in dict_num:
                dict_num[num]=1
            else:
                dict_num[num]+=1

        # Step II) Building list_num, O(u) Time, O(u) extra space
        # use list of tuple for slicing and sorting purpose
        list_num = [(freq, element) for element, freq in dict_num.items()]
        # Step III) Sorted(list_num) O(ulogu) time complexity, O(u) extra space since sorted create a new list
        # Step IV) O(k) Time Complexity and O(k) extra space
        top_k_freq = sorted(list_num)[-1:-k-1:-1]
        ans = [element for freq, element in top_k_freq]
        return ans


