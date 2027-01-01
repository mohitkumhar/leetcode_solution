class Solution:
    def countSubstrings(self, s: str) -> int:
        def isPal(i, j):
            return s[i : j + 1] == s[i : j + 1][::-1]

        n = len(s)
        count = 0

        for i in range(n):
            for j in range(i, n):
                if isPal(i, j):
                    count += 1
        return count
