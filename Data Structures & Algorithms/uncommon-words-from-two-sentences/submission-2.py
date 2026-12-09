class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        hm = Counter(s1.split(" ") + s2.split(" "))

        result = []
        for k,v in hm.items():
            if v == 1:
                result.append(k)

        return result
        
