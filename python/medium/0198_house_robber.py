
# https://leetcode.com/problems/house-robber/
class Solution:
    def rob(self, nums: list[int]) -> int:
        house1, house2 = 0, 0

        for money in nums:
            # Calculate current state
            temp = house1
            house1 = max(money + house2, house1)
            house2 = temp

        return house1