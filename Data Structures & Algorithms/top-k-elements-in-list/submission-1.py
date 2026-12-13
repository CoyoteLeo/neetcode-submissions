from collections import Counter
from heapq import heapify, heappop

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """
        核心思路 (Hash Map 計數 + Max-Heap 原地建堆)：
        1. 用 Counter 統計各元素頻率，耗時 O(N)。
        2. 透過負頻率 (-freq, num) 搭配 heapify 在 O(N) 時間內建立最大堆積。
        3. 連續彈出堆頂 k 次取得前 k 高頻元素，耗時 O(k log N)。
        """
        counter = Counter(nums)
        # 先建立列表再 heapify，建堆時間為線性 O(N)，優於逐個 heappush 的 O(N log N)
        heap = [(-freq, num) for num, freq in counter.items()]
        heapify(heap)
        return [heappop(heap)[1] for _ in range(k)]