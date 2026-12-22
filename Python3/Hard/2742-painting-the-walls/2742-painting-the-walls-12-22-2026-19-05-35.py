class Solution:
    def paintWalls(self, cost: list[int], time: list[int]) -> int:

        def solve(i, remainingWalls):
            if remainingWalls <= 0:
                return 0
            if i >= n:
                return float("inf")

            if memo[i][remainingWalls] != -1:
                return memo[i][remainingWalls]

            paintWall = cost[i] + solve(i + 1, remainingWalls - 1 - time[i])
            skipWall = solve(i + 1, remainingWalls)

            memo[i][remainingWalls] = min(paintWall, skipWall)
            return memo[i][remainingWalls]

        n = len(cost)
        memo = [[-1 for _ in range(n + 1)] for _ in range(n + 1)]

        return solve(0, n)
