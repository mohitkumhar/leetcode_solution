class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        prevSubArraySum = 0

        i = 0
        result = 1

        while i < n:
            j = i

            while j + 1 < n and nums[j] <= nums[j + 1]:
                j += 1

            currLen = j - i + 1

            # case 1: increment len by 1
            result = max(result, min(currLen + 1, n))

            # case 2: merge both subarray
            if i >= 2:
                changeLeft = nums[i - 2] <= nums[i]

                changeCurr = i + 1 < n and nums[i - 1] <= nums[i + 1]

                if changeLeft or changeCurr:
                    result = max(result, prevSubArraySum + currLen)

            prevSubArraySum = currLen
            i = j + 1

        return result
