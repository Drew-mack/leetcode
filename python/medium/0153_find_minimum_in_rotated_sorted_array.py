
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[0]
        while l <= r:
            # then we are in a non rotated section
            if nums[l] < nums[r]:
                res = min(nums[l], res)
            m = (l + r) // 2
            res = min(nums[m], res)

            # if mid point is >= left most value, then we are in the left sorted portion
            # need to search right, and vice versa
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1

        return res