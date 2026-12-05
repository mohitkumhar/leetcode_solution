class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for char in s:
            stack.append(char)

            if len(stack) >= 2:
                first = stack[-1]
                second = stack[-2]

                if (
                    abs(ord(first) - ord(second)) == 1
                    or abs(ord(first) - ord(second)) == 25
                ):
                    stack.pop()
                    stack.pop()

        return "".join(stack)
