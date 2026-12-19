class Solution:
    def canBeEqual(self, target: List[int], arr: List[int]) -> bool:
        counter = Counter(target)

        for i in arr:
            if counter[i] == 0:
                return False
            counter[i] -=1
        
        return True
