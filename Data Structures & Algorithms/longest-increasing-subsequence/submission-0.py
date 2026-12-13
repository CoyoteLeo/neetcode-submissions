from bisect import bisect_left
from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        """
        核心思路 (貪心策略 + 二分搜尋 / Patience Sorting)：
        維護一個嚴格遞增陣列 tails，其中 tails[k] 代表目前找到的所有
        「長度為 k + 1 的嚴格遞增子序列」中，最小的那個結尾元素。
        同長度的子序列，結尾數字越小越容易接上後續新元素（貪心最優性）。
        """
        tails = []

        for num in nums:
            # 1. 使用 bisect_left 在嚴格遞增的 tails 中尋找第一個 >= num 的索引位置
            # 關鍵細節：題目要求「嚴格遞增」，因此遇到相等值也必須用 bisect_left 替換，
            # 不可用 bisect_right（否則會把相同數字接在後面導致非嚴格遞增）
            idx = bisect_left(tails, num)

            # 2. 若 num 比 tails 中所有結尾元素都大，代表可延長最長遞增子序列
            if idx == len(tails):
                tails.append(num)
            else:
                # 3. 否則用更小的 num 覆蓋掉 tails[idx]，優化該長度子序列的結尾上限
                tails[idx] = num

        # tails 的長度即為最長嚴格遞增子序列的長度
        # （註：tails 內的元素序列本身不一定等於實際的 LIS，但長度保證精準）
        return len(tails)