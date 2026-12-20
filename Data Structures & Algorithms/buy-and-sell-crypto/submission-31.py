class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        j = 1
        maxP = 0

        while j < len(prices):
            profit = prices[j] - prices[i]
            maxP = max(maxP, profit)
            if prices[i] > prices[j]:
                i += 1
            else:
                j += 1

        return maxP