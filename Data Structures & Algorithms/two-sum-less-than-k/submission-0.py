class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums.sort()

        l = 0
        r = len(nums) - 1

        res = -1
        while l < r: 
            temp = nums[l] + nums[r]
            
            if temp < k:
                res = max(res, temp)
                l += 1
            else:
                r -=1
        return res