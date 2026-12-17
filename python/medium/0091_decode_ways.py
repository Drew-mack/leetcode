
# https://leetcode.com/problems/decode-ways/description/
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        one = 1
        two = 1 if s[0] != "0" else 0

        # Fill remaining states
        for i in range(2, n + 1):
            new = 0
            
            if s[i - 1] != "0":
                new += two

            if 10 <= int(s[i - 2:i]) <= 26:
                new += one
            temp = two
            two = new
            one = temp


        # Return answer
        return two