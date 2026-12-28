class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        # counter = Counter(s)

        # res = 0
        # for k,v in counter.items(): 
        #     if v % 2 != 0:
        #         res += 1

        # return res <= 1

        counter = set()
        for c in s:
            if c in counter:
                counter.remove(c)
            else:
                counter.add(c)
        return len(counter) <= 1

        