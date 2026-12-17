class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:

        dp = [[0 for _ in range(102)] for _ in range(102)]
        dp[0][0] = poured

        for row in range(query_row + 1):

            for col in range(row + 1):

                excess = (dp[row][col] - 1) / 2

                if excess > 0:
                    dp[row + 1][col + 1] += excess
                    dp[row + 1][col] += excess

        return min(1.0, dp[query_row][query_glass])
