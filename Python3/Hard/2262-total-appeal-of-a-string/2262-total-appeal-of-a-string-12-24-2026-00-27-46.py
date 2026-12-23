class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        ans = 0
        lastSeen = {}

        result = 0
        for i in range(n):
            leftSide = i - lastSeen.get(s[i], -1)
            rightSide = n - i

            result += leftSide * rightSide

            lastSeen[s[i]] = i

        return result
