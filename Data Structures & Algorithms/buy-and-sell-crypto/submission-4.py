class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lowest = prices[0]
        p = 0
        for i in range(len(prices)-1):
            if prices[i] < prices[i+1]:
                if lowest > prices[i]:
                    lowest = prices[i]
                if p < prices[i+1]-lowest:
                    p = prices[i+1]-lowest
        return p
        