class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        counter = Counter(arr)

        potential_distinct = []
        for key, value in counter.items():
            if value == 1:
                potential_distinct.append(key)

        if len(potential_distinct) >= k:
            return potential_distinct[k - 1]
        else:
            return ""