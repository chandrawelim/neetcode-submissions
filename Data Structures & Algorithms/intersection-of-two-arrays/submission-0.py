class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        counter1 = Counter(nums1)
        counter2 = Counter(nums2)

        res = set()
        for k,v in counter1.items():
            if k in counter2:
                res.add(k)
        
        for k,v in counter2.items():
            if k in counter1:
                res.add(k)

        return list(res)