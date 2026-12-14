class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """
        核心思路 (二維動態規劃 2D DP)：
        定義 dp[i][j] 為將 word1[:i]（前 i 個字元）轉換為 word2[:j]（前 j 個字元）所需的最少操作次數。
        - 若 word1[i - 1] == word2[j - 1]：無需操作，直接繼承 dp[i - 1][j - 1]。
        - 若 word1[i - 1] != word2[j - 1]：從三種操作（替換、刪除、插入）中取最小步數加 1。
        """
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # 1. 初始化 Base Cases：
        # word1[:i] 轉成空字串 ""，需要連續刪除 i 次
        for i in range(m + 1):
            dp[i][0] = i
        # 空字串 "" 轉成 word2[:j]，需要連續插入 j 次
        for j in range(n + 1):
            dp[0][j] = j

        # 2. 由上而下、由左而右填表
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    # 當前字元相同，不需要任何操作，直接沿用左上角結果
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # 當前字元不同，取「替換、刪除、插入」三種決策的最小值 + 1
                    dp[i][j] = 1 + min(
                        dp[i - 1][j - 1],  # 替換 (Replace)：將 word1[i-1] 改為 word2[j-1]
                        dp[i - 1][j],      # 刪除 (Delete)：刪去 word1[i-1]
                        dp[i][j - 1],      # 插入 (Insert)：在 word1[:i] 尾端補上 word2[j-1]
                    )

        return dp[m][n]