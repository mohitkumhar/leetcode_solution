class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:

        def solve(i, currSteps):
            if currSteps == steps:
                return 1 if i == 0 else 0
            if i < 0 or i >= arrLen:
                return 0
            if memo[i][currSteps] != -1:
                return memo[i][currSteps]

            rightJump = solve(i + 1, currSteps + 1)
            leftJump = solve(i - 1, currSteps + 1)
            stay = solve(i, currSteps + 1)

            memo[i][currSteps] = (rightJump + leftJump + stay) % MOD
            return memo[i][currSteps]

        memo = [[-1 for i in range(steps + 1)] for _ in range(min(arrLen, steps + 1))]

        MOD = 10**9 + 7

        return solve(0, 0)
