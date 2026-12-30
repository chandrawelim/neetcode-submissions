class Solution:
    def clearDigits(self, s: str) -> str:
        stack = []

        def isdigit(c):
            return ord("0") <= ord(c) <= ord("9")

        for ch in s:
            if isdigit(ch):
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)
        
