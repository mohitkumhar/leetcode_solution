class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:

        def solve(i):
            if i >= n:
                return 0
            if memo[i] != -1:
                return memo[i]

            result = 0
            currMax = 0
            for j in range(i, min(i + k, n)):
                if j < n:
                    currMax = max(currMax, arr[j])
                    length = j - i + 1
                    result = max(result, currMax * length + solve(j + 1))

            memo[i] = result
            return memo[i]

        n = len(arr)
        memo = [-1 for _ in range(n + 1)]
        return solve(0)
