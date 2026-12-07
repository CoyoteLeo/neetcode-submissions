class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0, 1]
        amount = 2
        while len(ans) < n + 2:
            for i in range(len(ans)):
                ans.append(ans[i] + 1)
        return ans[: n + 1]
