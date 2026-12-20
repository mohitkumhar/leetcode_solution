class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0

        for i in range(n):
            maxVal = float("-inf")
            minVal = float("inf")

            for j in range(i, n):
                maxVal = max(maxVal, nums[j])
                minVal = min(minVal, nums[j])

                count += maxVal - minVal

        return count


# O((10^3)^2) = O(10^6)

# O((10^3)^3) = O(10^9)
