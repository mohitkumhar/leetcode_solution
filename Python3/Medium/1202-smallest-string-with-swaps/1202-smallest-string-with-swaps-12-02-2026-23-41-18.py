class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        s = list(s)

        def find(target):
            if target == parent[target]:
                return target
            parent[target] = find(parent[target])  # Path compression
            return parent[target]

        def union(x, y):
            x_parent = find(x)
            y_parent = find(y)

            if x_parent == y_parent:
                return

            if rank[x_parent] < rank[y_parent]:
                parent[x_parent] = y_parent
            elif rank[x_parent] > rank[y_parent]:
                parent[y_parent] = x_parent
            else:
                parent[y_parent] = x_parent
                rank[x_parent] += 1

        parent = [i for i in range(len(s))]
        rank = [0] * n

        for pair in pairs:
            union(pair[0], pair[1])

        mp = {}
        for i in range(n):
            root = find(i)

            if root not in mp:
                mp[root] = []
            mp[root].append(i)

        for key, values in mp.items():
            string = []

            for value in values:
                string.append(s[value])

            string.sort()

            idx = 0
            for value in values:
                s[value] = string[idx]
                idx += 1

        return "".join(s)
