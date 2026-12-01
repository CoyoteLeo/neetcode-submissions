from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """
        核心思路 (Greedy + Two Pointers)：
        同一個字母只能出現在同一個片段中，因此只要某個字母出現在當前片段，
        該片段的右邊界就必須至少延伸到該字母在整個字串中「最後一次出現的位置」。
        """
        # 1. 預處理：記錄每個字元在字串中最後一次出現的索引，作為該字元的「最遠疆界」
        last = {ch: i for i, ch in enumerate(s)}

        ans = []
        start = 0  # 當前片段的起始索引
        end = 0    # 當前片段必須涵蓋的最遠右邊界

        # 2. 線性掃描字串，動態擴張當前片段的右邊界
        for i, ch in enumerate(s):
            # 納入新字元 ch 後，當前片段的右邊界至少要延伸到 last[ch]
            end = max(end, last[ch])

            # 3. 切割時機：當目前走到的索引 i 剛好追上最遠邊界 end，
            # 代表區間 [start, end] 內所有出現過的字母，在 i 之後都再也不會出現了
            if i == end:
                ans.append(end - start + 1)  # 結算當前片段長度
                start = i + 1                # 更新下一段的新起點

        return ans