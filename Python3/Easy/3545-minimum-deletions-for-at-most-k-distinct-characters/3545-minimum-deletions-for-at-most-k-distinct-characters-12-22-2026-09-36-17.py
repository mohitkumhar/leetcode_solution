class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = {}
        n = len(s)

        for i in range(n):
            count[s[i]] = count.get(s[i], 0) + 1

        countValues = []
        for val in count.values():
            countValues.append(val)
        countValues.sort(reverse=True)

        result = 0
        for i in range(len(countValues)):
            if i >= k:
                result += countValues[i]

        return result
