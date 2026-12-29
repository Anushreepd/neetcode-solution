class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_price = float("inf")
        selling_price = 0

        for day_price in prices:
            buy_price = min(buy_price, day_price)

            profit = day_price - buy_price
            selling_price = max(selling_price, profit)

        return selling_price
        