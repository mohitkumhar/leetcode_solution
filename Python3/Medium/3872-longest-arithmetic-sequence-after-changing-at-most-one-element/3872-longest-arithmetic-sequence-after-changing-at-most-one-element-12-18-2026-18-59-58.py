class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        result = 3
        length = 2

        for i in range(2, n):
            if nums[i - 1] - nums[i - 2] == nums[i] - nums[i - 1]:
                length += 1
            else:
                length = 2
            
            result = max(result, min(length + 1, n))

        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 != 0:
                continue

            d = gap // 2

            if nums[i] - nums[i - 1] == d:
                continue

            left = 1

            for j in range(i - 1, 0, -1):
                if nums[j] - nums[j - 1] == d:
                    left += 1
                else:
                    break

            right = 1

            for j in range(i + 1, n - 1):
                if nums[j + 1] - nums[j] == d:
                    right += 1
                else:
                    break

            result = max(result, left + right + 1)

        return result
