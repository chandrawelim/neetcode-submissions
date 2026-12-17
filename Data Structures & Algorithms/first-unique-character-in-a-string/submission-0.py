class Solution:
    def firstUniqChar(self, s: str) -> int:

        counter = Counter(s)

        for k,v in enumerate(s):
            if counter[v] == 1:
                return k
        return -1
