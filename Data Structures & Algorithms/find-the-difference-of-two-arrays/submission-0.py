class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        dict1 = {}
        dict2 = {}

        for i in nums1:
            dict1[i] = 1

        for j in nums2:
            dict2[j] = 1

        res1, res2 = [], []

        for num in dict1:
            if num not in dict2:
                res1.append(num)
        
        for num in dict2:
            if num not in dict1:
                res2.append(num)

        return [res1, res2]