# Best Time to Buy and Sell Stock (Easy - Sliding Window)
# Time Complexity: O(n), j moves forward by 1 every iteration, so at most n-1 iterations
# Auxiliary Space Complexity: O(1), i, j
# class Solution:
#     # prices=[7,1,5,3,6,4]
#     # expect 5
#     # prices=[5,1,5,6,7,1,10] 
#     # expect 9
#     def maxProfit(self, prices: List[int]) -> int:
#         # max profit is when we buy at the lowest price and sell at the highest price after it
#         n = len(prices)
#         i,j = 0, 1
#         recent_max = 0
#         while i<n-1 and j<n: # i is at most n-2, and j is at most n-1
#             # compare each pair iteratively, only when the diff is positive, and keep the biggest diff
#             if prices[j]-prices[i]>0 and j<n:
#                 if prices[j]-prices[i] > recent_max:
#                     recent_max = prices[j]-prices[i]
#                     j+=1
#                 else:
#                     j+=1
#             # if the diff is negative (or zero), set a new starting point
#             else:
#                 i=j
#                 j=i+1
#         return recent_max

# ==========================================================
# Best Time to Buy and Sell Stock (Easy)
# Dynamic Programming Method: track the fewest_buy so far and the max_profit so far
# Time Complexity: O(n), n = len(prices)
# Auxiliary Space Complexity: O(1), fewest_buy, max_profit, i

class Solution:
    # prices=[7,1,5,3,6,4]
    # expect 5
    # prices=[5,1,5,6,7,1,10] 
    # expect 9
    def maxProfit(self, prices: List[int]) -> int:
        fewest_buy = prices[0]
        max_profit = 0
        for i in prices:
            fewest_buy = min(fewest_buy, i)
            max_profit = max(max_profit, i-fewest_buy)

        return max_profit


