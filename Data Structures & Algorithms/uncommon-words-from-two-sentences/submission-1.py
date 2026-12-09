class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        array_one = s1.split(" ")
        array_two = s2.split(" ")

        hm = {}
        for i in array_one:
            if i in hm:
                hm[i] += 1
            else:
                hm[i] = 1

        for j in array_two:
            if j in hm:
                hm[j] += 1
            else:
                hm[j] = 1

        result = []
        for k,v in hm.items():
            if v == 1:
                result.append(k)

        return result
        
