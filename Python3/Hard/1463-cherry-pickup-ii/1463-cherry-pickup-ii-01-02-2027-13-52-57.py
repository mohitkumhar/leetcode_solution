class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:

        def isValid(col):
            return 0 <= col < n

        def solve(row, firstCol, secondCol):
            if row >= m:
                return 0
            if memo[row][firstCol][secondCol] != -1:
                return memo[row][firstCol][secondCol]

            count = 0
            if firstCol == secondCol:
                count += grid[row][firstCol]
            else:
                count += grid[row][firstCol]
                count += grid[row][secondCol]

            ans = 0
            for i in range(-1, 2):
                for j in range(-1, 2):

                    newFirstCol = i + firstCol
                    newSecondCol = j + secondCol

                    if isValid(newFirstCol) and isValid(newSecondCol):
                        ans = max(ans, solve(row + 1, newFirstCol, newSecondCol))

            memo[row][firstCol][secondCol] = ans + count
            return memo[row][firstCol][secondCol]

        m = len(grid)
        n = len(grid[0])

        memo = [
            [[-1 for _ in range(n + 1)] for _ in range(n + 1)] for _ in range(m + 1)
        ]

        return solve(0, 0, n - 1)
