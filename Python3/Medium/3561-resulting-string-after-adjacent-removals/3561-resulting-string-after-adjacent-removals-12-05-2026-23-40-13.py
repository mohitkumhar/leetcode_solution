class Solution:
    def resultingString(self, s: str) -> str:
        wake: list[str] = []
        
        for ch in s:
            if wake:
                diff = abs(ord(ch) - ord(wake[-1]))
                if diff == 1 or diff == 25:
                    wake.pop()
                    continue
            
            wake.append(ch)
            
        return "".join(wake)        