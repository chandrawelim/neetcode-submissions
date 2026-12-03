class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        
        counter_s = Counter(s) 
        counter_t = Counter(t)

        for c in counter_t:
            if c not in counter_s or counter_s[c] < counter_t[c]:
                return c