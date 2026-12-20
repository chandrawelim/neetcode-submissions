class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for k,v in enumerate(nums):
            find = target - v
            if find in hm:
                return [hm[find], k]
            hm[v] = k
        return []