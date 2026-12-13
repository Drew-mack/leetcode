
# https://leetcode.com/problems/sort-colors/
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        colors = defaultdict(int)
        for num in nums:
            colors[num] += 1

        index = 0
        for i in range(3):
            while colors[i]:
                nums[index] = i
                colors[i] -= 1
                index += 1
        return nums