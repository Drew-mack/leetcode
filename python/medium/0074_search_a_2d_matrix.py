
# https://leetcode.com/problems/search-a-2d-matrix/
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            l, r = 0, len(row) - 1

            # If its in this row, run binary search
            if row[l] <= target and row[r] >= target:
                while l <= r:
                    m = r + l // 2
                    if row[m] == target:
                        return True
                    if row[m] < target:
                        l = m + 1
                    elif row[m] > target:
                        r = m - 1
        return False