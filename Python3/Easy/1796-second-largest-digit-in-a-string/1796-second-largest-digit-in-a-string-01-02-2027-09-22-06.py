class Solution:
    def secondHighest(self, s: str) -> int:
        firstLargest = -1
        secondLargest = -1

        for char in s:
            if char.isdigit():
                digit = int(char)

                if digit > firstLargest:
                    secondLargest = firstLargest
                    firstLargest = digit
                elif digit > secondLargest and digit != firstLargest:
                    secondLargest = digit

        return secondLargest
