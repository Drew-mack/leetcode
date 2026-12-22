
# https://leetcode.com/problems/coin-change-ii/
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        # dp array is how many ways we can get each amount
        n = amount
        dp = [0] * (n + 1)

        # base case, only 1 way to get amount of 0
        dp[0] = 1

        # Iterate over coins
        for coin in coins:
            for i in range(coin, n + 1, 1):
                if coin <= i:
                    dp[i] += dp[i - coin]
                    
         
        return dp[n]
        # Return answer