class Solution:
    # prices=[7,1,5,3,6,4]
    # expect 5
    # prices=[5,1,5,6,7,1,10] (still stuck at this case)
    # expect 9
    def maxProfit(self, prices: List[int]) -> int:
        # max profit is when buy fewest price and sell largest price
        n = len(prices)
        i,j = 0, 1
        recent_max = 0
        while i<n-1 and j<n: # i max at n-2, and j max at n-1
            # compare the consecutive pair iteratively, and compair only the diff is positive and compare the most diff
            if prices[j]-prices[i]>0 and j<n:
                if prices[j]-prices[i] > recent_max:
                    recent_max = prices[j]-prices[i]
                    j+=1
                else:
                    j+=1
            else:
                i=j
                j=i+1
        return recent_max


