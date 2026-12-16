class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp = [0, 0]
        for idx in range(2, len(cost) + 1):
            dp.append(min(dp[idx - 2] + cost[idx - 2], dp[idx - 1] + cost[idx - 1]))
        return dp[-1]