class Solution:
    def checkValidString(self, s: str) -> bool:

        openingStack = []
        starStack = []
        closingStack = []

        for i, char in enumerate(s):
            if char == "(":
                openingStack.append(i)
            elif char == "*":
                starStack.append(i)

            else:
                if openingStack:
                    openingStack.pop()
                elif starStack:
                    starStack.pop()
                else:
                    return False

        while openingStack and starStack:
            if openingStack[-1] < starStack[-1]:
                openingStack.pop()
                starStack.pop()
            else:
                return False

        return not openingStack
