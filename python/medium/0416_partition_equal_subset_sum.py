
# https://leetcode.com/problems/partition-equal-subset-sum/description/
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        n = sum(nums)
        target = n // 2
        dp = [False] * (target + 1)
        dp[0] = True

        if n % 2 != 0:
            return False
        
        for num in nums:
            for i in range(target, -1, -1):
                if num <= i:
                    dp[i] = dp[i] or dp[i - num]
        return dp[target]