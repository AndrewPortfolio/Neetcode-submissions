class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i, j = 0, 1
        maxP = 0

        while j < len(prices):
            maxP = max(prices[j]-prices[i], maxP)

            if prices[i] > prices[j]:
                i += 1
            else:
                j += 1
        
        return maxP