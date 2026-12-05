
# https://leetcode.com/problems/3sum/
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        duplicates = set()

        for i in range(len(nums)):
            num = nums[i]
            if num in duplicates:
                continue
            l, r = i + 1, len(nums) - 1

            while l < r:
                val = num + nums[l] + nums[r]
                if val < 0:
                    l += 1
                elif val > 0:
                    r -= 1
                else:
                    res.append([num, nums[l], nums[r]])
                    duplicates.add(num)
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                    
        return res