class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        核心思路 (Hash Set 去重 + 連續序列起點過濾)：
        1. 將所有數字放入 set，實現 O(1) 成員查詢並自動去除重複元素。
        2. 遍歷去重後的 num_set，僅當 num - 1 不在集合中時，才將 num 視為某段連續序列的「最左端起點」。
        3. 從起點開始利用 length 作為步進偏移量一路往右探測 num + length，計算該段完整長度並更新最大值。
        """
        # 1. 建構雜湊集合（自動去重並支援 O(1) 查找），耗時 O(N)
        num_set = set(nums)
        longest = 0

        # 2. 遍歷去重後的集合（避免原陣列重複起點造成重複計算）
        for num in num_set:
            # 起點判定：若 num - 1 存在，代表 num 只是某段序列的中間節點，直接跳過
            if num - 1 not in num_set:
                curr_len = 1
                # curr_len 同時作為往右探測的偏移量與當前連續序列長度
                while num + curr_len in num_set:
                    curr_len += 1
                if curr_len > longest:
                    longest = curr_len

        return longest
