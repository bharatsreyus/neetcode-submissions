class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        leastSoFar = prices[0]
        maxprofit = 0

        for sell in prices[1:]:
            leastSoFar = min(leastSoFar, sell)
            maxprofit = max(maxprofit, sell - leastSoFar)

        return maxprofit