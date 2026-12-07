from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        """
        核心思路 (Bottom-Up 區間 DP - 按區間長度推進)：
        將問題轉化為在開區間 (left, right) 內，枚舉「最後一顆」戳破的氣球 k。
        外層迴圈依據區間跨度 length = right - left，從最小的區間（夾 1 顆氣球）
        逐步擴大到整個陣列（夾所有氣球），確保大區間查表時所有子區間皆已計算完畢。
        """
        # 1. 前後補上虛擬邊界 1（模擬超出邊界視為 1 的規則）
        nums = [1] + nums + [1]
        n = len(nums)

        # dp[left][right] 代表：戳破開區間 (left, right) 內所有氣球能獲得的最大硬幣數
        dp = [[0] * n for _ in range(n)]

        # 2. 按區間跨度 length = right - left 由小到大填表
        # length = 2 代表開區間內剛好夾著 1 顆氣球 (left + 1)
        # length = n - 1 代表開區間 (0, n - 1)，涵蓋所有原始氣球
        for length in range(2, n):
            # 確保右邊界 right = left + length 不會超出陣列範圍 (< n)
            for left in range(0, n - length):
                right = left + length
                best = 0

                # 3. 枚舉開區間 (left, right) 內最後一顆戳破的氣球 k
                for k in range(left + 1, right):
                    coins = (
                        dp[left][k]
                        + dp[k][right]
                        + nums[left] * nums[k] * nums[right]
                    )
                    if coins > best:
                        best = coins

                dp[left][right] = best

        return dp[0][n - 1]