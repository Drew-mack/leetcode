
# https://leetcode.com/problems/3sum-closest/?envType=problem-list-v2&envId=two-pointers
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n = len(nums)

        closest = (float("inf"), float("inf"))
        # iterate over every value in the list, making it the 1st selected every time
        for index, num in enumerate(nums):
            l, r = index + 1, n - 1
            while l < r:
                val = nums[l] + nums[r] + num
                if val == target:
                    return val
                elif val < target:
                    l += 1
                else:
                    r -= 1
                diff = abs(target - val)
                if closest[0] > diff:
                    closest = (diff, val)
        return closest[1]
                