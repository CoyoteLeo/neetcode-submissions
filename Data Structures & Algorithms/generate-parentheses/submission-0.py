class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        核心思路 (Backtracking 回溯法 + 合法前綴剪枝)：
        合法括號字串必須同時滿足兩個條件：
        1. 左括號 '(' 總數不超過 n（open_count < n 時才能放置左括號）。
        2. 任何前綴中右括號 ')' 數量絕不能超過左括號（close_count < open_count 時才能放置右括號）。
        透過可變串列 path 搭配 append / pop 進行狀態回溯，避免遞迴中頻繁複製字串。
        """
        ans = []
        path = []

        def backtrack(open_count: int, close_count: int) -> None:
            # Base Case：左右括號皆已放滿 n 個（字串總長度達 2 * n），組裝字串收進答案
            if len(path) == 2 * n:
                ans.append("".join(path))
                return

            # 分支 1：只要左括號還有額度，就嘗試放入 '('
            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count)
                path.pop()  # 回溯：撤銷選擇，還原路徑狀態

            # 分支 2：只有當「已使用的右括號 < 已使用的左括號」時，放入 ')' 才不會導致括號失衡
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1)
                path.pop()  # 回溯：撤銷選擇，還原路徑狀態

        backtrack(0, 0)
        return ans