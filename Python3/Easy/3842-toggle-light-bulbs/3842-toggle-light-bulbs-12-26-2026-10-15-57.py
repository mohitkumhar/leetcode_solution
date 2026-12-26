class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        counter = {}
        for bulb in bulbs:
            if bulb not in counter:
                counter[bulb] = True
            else:
                counter[bulb] = False if counter[bulb] == True else True

        result = []
        for key, value in counter.items():
            if value == True:
                result.append(key)

        return sorted(result)
