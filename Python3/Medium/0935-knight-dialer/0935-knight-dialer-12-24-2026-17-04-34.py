class Solution:
    def knightDialer(self, n: int) -> int:
        MOD = 10**9 + 7
        nextCell = {
            0: [4, 6],
            1: [6, 8],
            2: [7, 9],
            3: [4, 8],
            4: [0, 3, 9],
            5: [],
            6: [0, 1, 7],
            7: [2, 6],
            8: [1, 3],
            9: [2, 4],
        }

        def solve(n, cell):
            if n == 0:
                return 1

            key = (n, cell)
            if key in memo:
                return memo[n, cell]

            count = 0
            for neiCell in nextCell.get(cell, []):
                count = (count + solve(n - 1, neiCell)) % MOD

            memo[key] = count
            return count

        memo = {}

        result = 0
        for cell in range(0, 10):
            result = (result + solve(n - 1, cell)) % MOD

        return result
