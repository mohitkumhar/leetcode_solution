class Solution:
    def minDifficulty(self, jobDifficulty: list[int], d: int) -> int:
        if len(jobDifficulty) < d:
            return -1

        def solve(idx, day):
            if day == 1:
                return max(jobDifficulty[idx:])
            if idx < 0:
                return float("inf")

            if memo[idx][day] != -1:
                return memo[idx][day]

            finalResult = float("inf")
            currMax = 0
            for i in range(idx, len(jobDifficulty) - 1):
                currMax = max(currMax, jobDifficulty[i])
                result = currMax + solve(i + 1, day - 1)

                finalResult = min(finalResult, result)

            memo[idx][day] = finalResult
            return memo[idx][day]

        n = len(jobDifficulty)
        memo = [[-1 for _ in range(d + 1)] for _ in range(n + 1)]

        return solve(0, d)
