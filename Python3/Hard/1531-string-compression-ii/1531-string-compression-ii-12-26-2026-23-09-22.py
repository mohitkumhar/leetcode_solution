class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:

        def solve(i, prev, freq, k):
            if k < 0:
                return float("inf")
            if i >= len(s):
                return 0

            key = (i, prev, freq, k)
            if key in memo:
                return memo[key]

            delete_i = solve(i + 1, prev, freq, k - 1)

            keep_i = 0

            if ord(s[i]) - ord("a") == prev:
                oneMoreAdded = 0
                if freq == 1 or freq == 9 or freq == 99:
                    oneMoreAdded = 1

                keep_i = oneMoreAdded + solve(i + 1, prev, freq + 1, k)
            else:
                keep_i = 1 + solve(i + 1, ord(s[i]) - ord("a"), 1, k)

            memo[key] = min(delete_i, keep_i)
            return memo[key]

        memo = {}

        return solve(0, 25, 0, k)
