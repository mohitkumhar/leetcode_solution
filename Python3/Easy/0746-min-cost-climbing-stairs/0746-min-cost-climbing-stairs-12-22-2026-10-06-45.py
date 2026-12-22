class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        target = len(cost)

        dp = [0] * (target + 1)

        dp[0] = 0
        dp[1] = 0
        dp[2] = min(cost[0], cost[1])

        for i in range(3, target + 1):
            dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])

        return dp[target]
