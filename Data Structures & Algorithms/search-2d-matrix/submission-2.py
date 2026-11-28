class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for row in range(len(matrix)):
            first = matrix[row][0]
            last = matrix[row][-1] 

            if first <= target <= last:
                # do binary search
                l, r = 0, len(matrix[row]) - 1
                while l <= r:  
                    mid_idx = int((l + r) / 2)
                    mid_val = matrix[row][mid_idx]

                    if mid_val > target:
                        r = mid_idx - 1
                    elif mid_val < target:
                        l = mid_idx + 1
                    else:
                        return True
            else:
                continue
        return False
