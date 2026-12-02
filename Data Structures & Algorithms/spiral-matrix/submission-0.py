class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        t, b = 0, len(matrix) - 1
        l, r = 0, len(matrix[0]) - 1

        while t <= b and l <= r:
            # 1. 從左到右走訪 top 列
            for c in range(l, r + 1):
                ans.append(matrix[t][c])
            t += 1

            # 2. 從上到下走訪 right 欄
            for row in range(t, b + 1):
                ans.append(matrix[row][r])
            r -= 1

            # 3. 從右到左走訪 bottom 列（需確認上下邊界尚未交錯）
            if t <= b:
                for c in range(r, l - 1, -1):
                    ans.append(matrix[b][c])
                b -= 1

            # 4. 從下到上走訪 left 欄（需確認左右邊界尚未交錯）
            if l <= r:
                for row in range(b, t - 1, -1):
                    ans.append(matrix[row][l])
                l += 1

        return ans