class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:

        counter1 = Counter(nums1)

        res = []
        for i in nums2:
            if counter1[i] >= 1:
                counter1[i] = 0
                res.append(i)

        return res