class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = set()
        for i in nums1:
            for j in nums2:
                if i == j:
                    res.add(i)
                    
        return list(res)



        # counter1 = Counter(nums1)
        # counter2 = Counter(nums2)

        # res = set()
        # for k,v in counter1.items():
        #     if k in counter2:
        #         res.add(k)
        
        # for k,v in counter2.items():
        #     if k in counter1:
        #         res.add(k)

        # return list(res)