class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        left = 0
        max_profit = 0
        for right in range(n) :
            while prices[left] > prices[right] :
                left += 1
            current_profit = prices[right] - prices[left] 
            if current_profit > max_profit :
                max_profit = current_profit

        return max_profit            
