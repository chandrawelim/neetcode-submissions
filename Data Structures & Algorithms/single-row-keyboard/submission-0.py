class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        dict = {}
        for k,v in enumerate(keyboard):
            dict[v] = k

        total = 0
        prev = 0

        for char in word:
            current_position = dict[char]
            total += abs(current_position - prev)
            prev = current_position

        return total