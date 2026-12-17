class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:

        def solve(i, j):
            if i == 0 and j == 0:
                return poured
            if i < 0 or j < 0 or i < j:
                return 0
            if memo[i][j] != -1:
                return memo[i][j]

            leftBucket = max(0, (solve(i - 1, j - 1) - 1) / 2)
            rightBucket = max(0, (solve(i - 1, j) - 1) / 2)

            memo[i][j] = leftBucket + rightBucket

            return memo[i][j]

        memo = [[-1 for _ in range(101)] for _ in range(101)]
        return min(1.0, solve(query_row, query_glass))
