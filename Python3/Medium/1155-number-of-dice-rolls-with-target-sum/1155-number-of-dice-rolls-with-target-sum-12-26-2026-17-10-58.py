class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:

        def solve(i, currSum):
            if i == n:
                return 1 if currSum == target else 0
            if i >= n or currSum > target:
                return 0

            key = (i, currSum)
            if key in memo:
                return memo[key]

            result = 0
            for j in range(1, k + 1):
                result = (result + solve(i + 1, currSum + j)) % MOD

            memo[key] = result
            return memo[key]

        MOD = 10**9 + 7
        memo = {}

        return solve(0, 0)
