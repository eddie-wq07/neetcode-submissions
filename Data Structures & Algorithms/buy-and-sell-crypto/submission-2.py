class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        L, R = 0, 1
        
        for i in range(len(prices) - 1):
            if prices[R] < prices[L]: 
                L = R
            else: 
                profit = max(prices[R] - prices[L], profit)
            
            R += 1
        
        return profit


            