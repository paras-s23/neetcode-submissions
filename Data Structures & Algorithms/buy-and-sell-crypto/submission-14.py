class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minSell = prices[0]

        for price in prices:
            minSell = min(price, minSell)
            maxProfit = max(maxProfit, price - minSell)
        return maxProfit