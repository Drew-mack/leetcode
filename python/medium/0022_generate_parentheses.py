
# https://leetcode.com/problems/generate-parentheses/
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res, s = [], ""

        def dfs(s, open, close):
            if open == n and close == n:
                res.append(s)
                return
            
            if open < n:
                dfs(s + "(", open + 1, close)     

            if close < open:
                dfs(s + ")", open, close + 1)

        dfs(s, 0, 0)
        return res