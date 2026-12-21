class Solution:
    def integerBreak(self, n: int) -> int:

        def solve(n):
            if n == 1:
                return 1
            if memo[n] != -1:
                return memo[n]

            maxProd = float("-inf")

            for i in range(1, n):
                prod = i * max(n - i, solve(n - i))

                maxProd = max(maxProd, prod)

            memo[n] = maxProd
            return memo[n]

        memo = [-1 for _ in range(n + 1)]
        return solve(n)
