class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        dict = {}
        for k,v in zip(heights, names):
            dict[k] = v
        
        res = []
        for h in reversed(sorted(heights)):
            res.append(dict[h])

        return res