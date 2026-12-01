from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = -prices[0]
        sell = float('-inf')
        rest = 0

        for price in prices[1:]:
            # 確保等號右邊全都是「昨天」的舊狀態
            buy, sell, rest = (
                max(rest - price, buy),  # 昨天空手今天買 vs 繼續持股
                buy + price,             # 昨天持股今天賣
                max(rest, sell)          # 昨天繼續空手 vs 昨天賣出今天解凍
            )

        return max(sell, rest)