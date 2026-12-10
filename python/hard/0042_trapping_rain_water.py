
# https://leetcode.com/problems/trapping-rain-water/
class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
            
        units = 0
        l, r = 0, len(height) - 1
        max_l, max_r = height[l], height[r]
        while l < r:
            if max_l < max_r:
                l += 1
                max_l = max(max_l, height[l])
                units += max_l - height[l]
            else:
                r -= 1
                max_r = max(max_r, height[r])
                units += max_r - height[r]

        return units
            