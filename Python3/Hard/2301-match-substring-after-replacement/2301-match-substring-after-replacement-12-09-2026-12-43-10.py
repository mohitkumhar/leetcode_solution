class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        counter = {}

        for u, v in mappings:
            if u not in counter:
                counter[u] = set()
            counter[u].add(v)

        m = len(s)
        n = len(sub)
        for i in range(m - n + 1):
            found = True

            for j in range(n):
                if s[i + j] == sub[j]:
                    continue

                else:
                    if sub[j] not in counter or s[i + j] not in counter.get(sub[j], []):
                        found = False
                        break
            if found:
                return True

        return False
