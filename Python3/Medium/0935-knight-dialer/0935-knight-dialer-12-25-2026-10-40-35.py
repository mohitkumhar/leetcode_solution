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

        dp = [[0 for _ in range(10)] for _ in range(n)]

        for cell in range(10):
            dp[0][cell] = 1

        for i in range(1, n):

            for cell in range(0, 10):
                ans = 0
                for adjCell in nextCell[cell]:
                    ans = (ans + dp[i - 1][adjCell]) % MOD

                dp[i][cell] = ans

        result = 0
        for cell in range(0, 10):
            result = (result + dp[n - 1][cell]) % MOD

        return result
