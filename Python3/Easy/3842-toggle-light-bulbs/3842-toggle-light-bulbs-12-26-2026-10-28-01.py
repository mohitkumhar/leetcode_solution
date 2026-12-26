class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        counter = set()
        for bulb in bulbs:
            if bulb not in counter:
                counter.add(bulb)
            else:
                counter.remove(bulb)

        return sorted(list(counter))
