class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # 1. 確保 nums1 永遠是較短的陣列
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2

        # 二分搜尋 nums1 的切割位置（0 到 m 共有 m+1 個縫隙可切）
        low, high = 0, m

        while low <= high:
            cut1 = (low + high) // 2  # nums1 切在第 cut1 個元素前
            cut2 = half - cut1        # nums2 連動切在第 cut2 個元素前

            # 2. 取得切割線兩側的四個關鍵邊界值
            L1 = nums1[cut1 - 1] if cut1 > 0 else float('-inf')
            R1 = nums1[cut1]     if cut1 < m else float('inf')
            L2 = nums2[cut2 - 1] if cut2 > 0 else float('-inf')
            R2 = nums2[cut2]     if cut2 < n else float('inf')

            # 3. 交叉檢查：左半邊最大值 <= 右半邊最小值
            if L1 <= R2 and L2 <= R1:
                if (m + n) % 2 == 1:
                    return float(max(L1, L2))
                return (max(L1, L2) + min(R1, R2)) / 2.0

            # 4. 調整切割區間
            elif L1 > R2:
                high = cut1 - 1  # nums1 左邊數值太大，切割點往左縮
            else:
                low = cut1 + 1   # nums2 左邊數值太大，nums1 切割點往右擴

        return 0.0