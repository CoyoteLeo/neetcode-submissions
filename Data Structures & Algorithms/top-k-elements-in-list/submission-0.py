from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """
        核心思路 (Hash Map 計數 + Bucket Sort 桶排序)：
        陣列總長度為 N，因此任何數字的出現頻率必然落在 [1, N] 之間。
        將「出現頻率」直接作為陣列索引（桶子編號），把相同頻率的數字放進同一個桶子，
        最後從最大頻率 N 倒序往回掃描收集前 k 個數字，即可在嚴格線性時間 O(N) 內完成，
        完全免去堆積或排序的 O(log N) 開銷。
        """
        # 1. 統計每個數字出現的總次數 -> {數字: 出現頻率}，耗時 O(N)
        counter = Counter(nums)

        # 2. 建立頻率桶陣列，索引範圍 0 ~ len(nums)（因為單一元素最多出現 len(nums) 次）
        # 注意：必須用列表推導式建立獨立的空串列，避免 [[] ] * (n + 1) 造成淺拷貝共用參考
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in counter.items():
            buckets[freq].append(num)

        # 3. 從高頻到低頻倒序掃描桶子（頻率 0 不可能有元素，故掃描到 1 即可）
        ans = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                ans.append(num)
                # 一旦收集滿 k 個高頻元素立刻提前終止回傳
                if len(ans) == k:
                    return ans

        return ans