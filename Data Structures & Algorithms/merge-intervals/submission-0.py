class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        """
        核心思路 (Greedy + 區間起點排序)：
        1. 先按區間左端點 (start) 由小到大排序，確保所有可能與當前區間重疊的區間都緊鄰在後。
        2. 維護結果陣列 ans，依序將後續區間與 ans[-1] 比對：
           - 若當前起點 <= ans[-1] 的終點（含端點剛好相接），代表重疊，將右端點更新為兩者較大值。
           - 否則代表完全斷開，直接將當前區間作為新的獨立區間加入 ans。
        """
        # 1. 按區間起點升序排序，耗時 O(N log N)
        intervals.sort(key=lambda ele: ele[0])

        # 初始化結果陣列（複製內層 list 避免原地修改呼叫端的原始輸入資料）
        ans = [list(intervals[0])]

        # 2. 線性掃描剩餘區間進行貪心合併，耗時 O(N)
        for idx in range(1, len(intervals)):
            start, end = intervals[idx]

            # 若當前區間起點小於等於上一個區間終點，代表兩者重疊（包含端點相接如 [1,4] 與 [4,5]）
            if start <= ans[-1][1]:
                # 合併後的右端點取兩者最大值（防止大區間包住小區間時右端點被覆蓋縮小）
                ans[-1][1] = max(end, ans[-1][1])
            else:
                # 兩區間完全不重疊，直接加入結果陣列
                ans.append([start, end])

        return ans