class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        currWord = ""

        for word in words:
            currWord += word

            if currWord == s:
                return True
        return False
