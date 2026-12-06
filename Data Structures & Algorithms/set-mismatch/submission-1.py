class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        # occur twice
        # number that missing
        counter = Counter(nums)

        duplicated = None
        missing = None
        for i in range(1, len(nums) + 1):
            if counter[i] == 2:
                duplicated = i
            elif counter[i] == 0:
                missing = i

        return [duplicated, missing]