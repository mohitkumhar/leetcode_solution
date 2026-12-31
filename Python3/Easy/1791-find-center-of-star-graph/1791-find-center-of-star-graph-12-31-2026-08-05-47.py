class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:

        counter = {}

        for i in edges:
            for j in i:
                counter[j] = counter.get(j, 0) + 1

        max_freq = 0
        center = 0

        for node, freq in counter.items():
            if freq > max_freq:
                max_freq = freq
                center = node

        return center
