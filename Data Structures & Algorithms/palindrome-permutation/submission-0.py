class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        counter = Counter(s)

        res = 0
        for k,v in counter.items(): 
            if v % 2 != 0:
                res += 1

        return res <= 1