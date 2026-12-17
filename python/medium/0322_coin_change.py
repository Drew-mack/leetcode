
# https://leetcode.com/problems/coin-change/
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        
        # Initialize DP array, case with 0 coins
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        # Iterate over every amount
        for i in range(1, amount + 1):
            # Iterate over every coin
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)


        # Return answer or -1 if impossible
        return dp[amount] if dp[amount] != float("inf") else -1