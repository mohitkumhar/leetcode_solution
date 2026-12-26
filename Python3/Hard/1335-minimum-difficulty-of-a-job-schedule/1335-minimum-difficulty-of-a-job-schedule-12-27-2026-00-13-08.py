class Solution:
    def minDifficulty(self, jobDifficulty: list[int], d: int) -> int:
        if len(jobDifficulty) < d:
            return -1
        n = len(jobDifficulty)

        dp = [[float("inf") for _ in range(d + 1)] for _ in range(n + 1)]

        for i in range(n):
            dp[i][1] = max(jobDifficulty[i:])

        for day in range(2, d + 1):

            for i in range(0, n - day + 1):

                currMax = 0
                finalResult = float("inf")

                for j in range(i, n - day + 1):

                    currMax = max(currMax, jobDifficulty[j])
                    result = currMax + dp[j + 1][day - 1]

                    finalResult = min(finalResult, result)

                dp[i][day] = finalResult

        return dp[0][d]
