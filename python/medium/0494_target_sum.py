
# https://leetcode.com/problems/target-sum/description/
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)

        if abs(target) > total or (total + target) % 2 != 0:
            return 0

        p = (total + target) // 2

        # dp[i] = number of subsets that sum to i
        dp = [0] * (p + 1)
        dp[0] = 1

        for num in nums:
            for i in range(p, num - 1, -1):
                dp[i] += dp[i - num]

        return dp[p]