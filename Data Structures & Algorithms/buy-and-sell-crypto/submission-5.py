class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        l = 0
        r = (len(prices) - 1)
        for r in range(len(prices)):
            while l < r:
                if prices[l] < prices[r]:
                    profit = prices[r] - prices[l]
                    best = max(profit, best)
                    r -= 1
                else:
                    l += 1  
        return best

            
            