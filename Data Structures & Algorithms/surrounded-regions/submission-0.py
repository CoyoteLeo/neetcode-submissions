class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        核心思路 (逆向思維 + 迭代 DFS 原地標記)：
        1. 任何與矩陣四條邊界上的 'O' 相連通的 'O' 都絕對不會被包圍。
        2. 從四條邊界的 'O' 出發執行迭代 DFS（使用 stack 避免遞迴深度限制），
           在推入堆疊的當下立即將格子原地標記為 '#'（兼具 visited 去重作用，省去額外 set 空間）。
        3. 最後掃描整張矩陣：剩餘未被標記的 'O' 代表被包圍，翻轉為 'X'；標記為 '#' 者還原回 'O'。
        """
        m, n = len(board), len(board[0])
        stack = []

        def mark_and_push(r: int, c: int) -> None:
            """若座標合法且為未走訪的 'O'，立即原地標記為 '#' 並推入堆疊"""
            if 0 <= r < m and 0 <= c < n and board[r][c] == "O":
                board[r][c] = "#"
                stack.append((r, c))

        # 1. 掃描左右兩條邊界與上下兩條邊界，收集所有邊界 'O' 作為 DFS 起點
        for r in range(m):
            mark_and_push(r, 0)
            mark_and_push(r, n - 1)
        for c in range(1, n - 1):  # 避開四個角落重複檢查
            mark_and_push(0, c)
            mark_and_push(m - 1, c)

        # 2. 迭代 DFS 擴散標記所有與邊界連通的安全 'O'
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while stack:
            r, c = stack.pop()
            for dr, dc in directions:
                mark_and_push(r + dr, c + dc)

        # 3. 全圖掃描：翻轉被包圍的 'O' -> 'X'，並將受保護的 '#' 還原為 'O'
        for r in range(m):
            for c in range(n):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"