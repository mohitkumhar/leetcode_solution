class Solution:
    def numDecodings(self, s: str) -> int:

        def solve(i):
            if i == n:
                return 1
            if s[i] == "0":
                return 0
            if memo[i] != -1:
                return memo[i]

            result = 0
            if i + 1 < n:
                if s[i] == "1" or (s[i] == "2" and int(s[i + 1]) <= 6):
                    result += solve(i + 2)

            result += solve(i + 1)

            memo[i] = result
            return memo[i]

        n = len(s)
        memo = [-1 for _ in range(n + 1)]

        return solve(0)
