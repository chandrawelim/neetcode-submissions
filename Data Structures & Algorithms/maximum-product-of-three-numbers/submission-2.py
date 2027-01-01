class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        max3 = nums[-3] * nums[-2] * nums[-1]
        min2_max1 = nums[0] * nums[1] * nums[-1]
        return max(max3, min2_max1)
