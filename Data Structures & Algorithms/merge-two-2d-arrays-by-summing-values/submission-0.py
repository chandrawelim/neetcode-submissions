class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        dict = { }
        for k,v in nums1:
            dict[k] = v

        for k,v in nums2:
            if k in dict:
                dict[k] += v
            else:
                dict[k] = v
        
        return [[k, v] for k, v in sorted(dict.items())]
