class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {} # val -> index

        for k, v in enumerate(nums):
            diff = target - v
            if diff in hm:
                return [hm[diff], k]
            hm[v] = k