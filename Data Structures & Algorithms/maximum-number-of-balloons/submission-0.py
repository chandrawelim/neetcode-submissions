class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        dictBalloon = {
            "b":1,
            "a":1,
            "l":2,
            "o":2,
            "n":1
        }

        counts = Counter(text)
        
        limits= []
        for char, needed in dictBalloon.items():
            available = counts.get(char, 0)
            limits.append(available // needed)
        return min(limits)