class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        counter = Counter(arr1)
        result = []
        for i in range(len(arr2)):
            if arr2[i] in counter:
                for j in range(counter[arr2[i]]):
                    result.append(arr2[i])
                    counter[arr2[i]] -= 1

        for k in sorted(counter):
            for _ in range(counter[k]):
                result.append(k)        

        return result