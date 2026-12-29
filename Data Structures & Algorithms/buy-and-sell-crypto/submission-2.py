class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        left = 0
        min_left = prices[0]
        right = 1
        max_profit = 0

        while left < right and right < len(prices):
            profit = prices[right] - prices[left]
            max_profit = max(profit, max_profit)

            # if this is the new min value,
            # make the left pointer start there,
            # and continue to iterate through the right --> end
            if prices[right] < min_left:
                min_left = prices[right]
                left = right
                right += 1
            # if the min left value still stands, just move right pointer
            else:
                right += 1

        return max_profit