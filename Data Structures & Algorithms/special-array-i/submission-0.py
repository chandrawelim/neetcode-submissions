class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        # each pair must be different
        # 1 even, other odd
        # create combination for each element
        for i in range(1, len(nums)):
            if nums[i] % 2 == nums[i - 1] % 2:
                return False
        return True