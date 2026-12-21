class Solution:
    def maxDotProduct(self, nums1: list[int], nums2: list[int]) -> int:

        def solve(i, j):
            if i >= m or j >= n:
                return float("-inf")
            if memo[i][j] != -1:
                return memo[i][j]

            takeBoth = (nums1[i] * nums2[j]) + max(0, solve(i + 1, j + 1))

            skipNums1 = solve(i + 1, j)
            skipNums2 = solve(i, j + 1)

            memo[i][j] = max(skipNums1, skipNums2, takeBoth)

            return memo[i][j]

        m = len(nums1)
        n = len(nums2)

        memo = [[-1 for _ in range(n + 1)] for _ in range(m + 1)]
        return solve(0, 0)
