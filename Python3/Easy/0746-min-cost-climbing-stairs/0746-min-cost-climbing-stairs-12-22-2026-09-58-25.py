class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        def solve(i):
            if i >= target:
                return 0

            if memo[i] != -1:
                return memo[i]

            jumpOne = cost[i] + solve(i + 1)
            jumpTwo = cost[i] + solve(i + 2)

            memo[i] = min(jumpOne, jumpTwo)
            return memo[i]

        target = len(cost)
        memo = [-1] * (target + 1)

        return min(solve(0), solve(1))
