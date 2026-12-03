class Solution:
    def findLucky(self, arr: List[int]) -> int:
        counter = Counter(arr)

        result = -1
        for k,v in sorted(counter.items()):
            if k == v:
                result = k
                
        return result