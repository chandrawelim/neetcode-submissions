class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {} # val -> index

        for k, v in enumerate(nums):
            hm[v] = k
        
        for k, v in enumerate(nums):
            find = target - v
            if find in hm and hm[find] != k:
                return [k, hm[find]]
            
            
