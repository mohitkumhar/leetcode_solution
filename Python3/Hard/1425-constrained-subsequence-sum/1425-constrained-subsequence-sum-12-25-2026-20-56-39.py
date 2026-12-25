class Solution:
    def constrainedSubsetSum(self, nums: list[int], k: int) -> int:
        t = nums[:]
        n = len(nums)
        heap = [(-nums[0], 0)]

        result = nums[0]
        for i in range(1, n):

            while i - heap[0][1] > k:
                heapq.heappop(heap)

            t[i] = max(t[i], nums[i] - heap[0][0])
            heapq.heappush(heap, (-t[i], i))

            result = max(result, t[i])

        return result
