class Solution:
    def maxDifference(self, s: str) -> int:
        counter = Counter(s)

        max_odds = 0
        min_even = float('inf')

        for k,v in counter.items():
            if v % 2 == 0:
                min_even = min(v, min_even)
            else:
                max_odds = max(v, max_odds)

        diff = max_odds - min_even

        return diff