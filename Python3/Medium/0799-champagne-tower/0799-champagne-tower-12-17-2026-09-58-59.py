class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:

        def solve(i, j):
            if i == 0 and j == 0:
                return poured
            if i < j or i < 0 or j < 0:
                return 0.0

            if memo[i][j] != -1:
                return memo[i][j]

            leftUpJug = (solve(i - 1, j - 1) - 1) / 2
            rightUpJug = (solve(i - 1, j) - 1) / 2

            if leftUpJug < 0:
                leftUpJug = 0
            if rightUpJug < 0:
                rightUpJug = 0

            memo[i][j] = leftUpJug + rightUpJug
            return memo[i][j]

        memo = [[-1 for _ in range(100 + 1)] for _ in range(100 + 1)]

        return min(1.0, solve(query_row, query_glass))
