class Solution:
    def minimumValueSum(self, nums: List[int], andValues: List[int]) -> int:

        def solve(i, j, currVal):
            if i >= n:
                if j >= m:
                    return 0
                else:
                    return float("inf")
            elif j >= m:
                return float("inf")

            key = (i, j, currVal)

            if key in memo:
                return memo[key]

            currVal &= nums[i]

            take_i = float("inf")
            if currVal == andValues[j]:
                take_i = nums[i] + solve(i + 1, j + 1, -1)

            notTake_i = solve(i + 1, j, nums[i] & currVal)

            memo[key] = min(take_i, notTake_i)
            return memo[key]

        n = len(nums)
        m = len(andValues)

        memo = {}

        result = solve(0, 0, -1)

        return result if result != float("inf") else -1
