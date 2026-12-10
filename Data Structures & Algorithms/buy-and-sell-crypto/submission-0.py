class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        left=0
        for index in range(1,len(prices)):
            right=index
            if prices[right]>prices[left]:
                new_profit=prices[right]-prices[left]
                profit=max(new_profit,profit)
            else:
                left=right
        return profit
            

            

        