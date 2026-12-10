import heapq
from typing import List

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        核心思路 (Min-Heap / 修改版 Dijkstra)：
        將問題轉化為「在所有從起點到終點的路徑中，尋找路徑最大高度的最小值」。
        利用 Min-Heap 每次優先擴張「目前可達邊界中海拔最低的格子」，
        並沿途追蹤路徑上遇過的最大高度 max_time，首次抵達終點時即為最優解。
        """
        n = len(grid)
        # 堆積元素格式：(該格子的海拔高度, 列索引 r, 欄索引 c)
        min_heap = [(grid[0][0], 0, 0)]
        
        # 在推入 Heap 的當下就標記 visited，避免同一格子被多個鄰居重複推入
        visited = {(0, 0)}
        max_time = 0
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while min_heap:
            elevation, r, c = heapq.heappop(min_heap)
            
            # 更新目前這條路徑必須等待的最低水位（取沿途經過的最大海拔）
            max_time = max(max_time, elevation)

            # 首次抵達右下角終點，由於每次都挑最低海拔擴張，此時必為全局最小時間
            if r == n - 1 and c == n - 1:
                return max_time

            # 探索上下左右四個相鄰格子
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    heapq.heappush(min_heap, (grid[nr][nc], nr, nc))

        return max_time