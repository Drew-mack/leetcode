
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/description/?envType=daily-question&envId=2026-12-15
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        left, right = [1] * n, [1] * n

        # Longest non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # No replacement
        best = max(left)

        # Replace first or last element
        best = max(best, 1 + right[1], left[n - 2] + 1)

        # Replace each interior element
        for i in range(1, n - 1):

            # Extend either side independently
            best = max(best, left[i - 1] + 1,
                             right[i + 1] + 1)

            # Connect both sides
            if nums[i - 1] <= nums[i + 1]:
                best = max(best, left[i - 1] + 1 + right[i + 1])

        return best