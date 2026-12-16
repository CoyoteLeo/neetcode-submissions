class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        核心思路 (Fixed-Size Sliding Window + 26 字母頻率陣列)：
        1. 「s2 包含 s1 的排列」等價於「s2 存在一個長度為 m = len(s1) 的連續子字串，
           其 26 個小寫字母出現頻率與 s1 完全相同」。
        2. 先統計 s1 與 s2 前 m 個字元的頻率；若直接相等則回傳 True。
        3. 接著將長度固定為 m 的視窗每次右移一格：右端加入 s2[i]、左端移出 s2[i - m]，
           每次更新後比對 window == count1。
        """
        m, n = len(s1), len(s2)
        if m > n:
            return False

        count1 = [0] * 26
        window = [0] * 26
        base = ord("a")

        # 1. 初始化 s1 的目標頻率，以及 s2 第一個長度為 m 的視窗
        for i in range(m):
            count1[ord(s1[i]) - base] += 1
            window[ord(s2[i]) - base] += 1

        if window == count1:
            return True

        # 2. 固定長度 m 往右滑動：右邊進 s2[i]，左邊出 s2[i - m]
        for i in range(m, n):
            window[ord(s2[i]) - base] += 1
            window[ord(s2[i - m]) - base] -= 1

            if window == count1:
                return True

        return False