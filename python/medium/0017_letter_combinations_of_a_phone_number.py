
# https://leetcode.com/problems/letter-combinations-of-a-phone-number/
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res, cur = [], []
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        def dfs(i):
            if i >= len(digits):
                res.append("".join(cur.copy()))
                return

            if int(digits[i]) == 1:
                return
            
            for j in range(len(phone[digits[i]])):
                cur.append(phone[digits[i]][j])
                dfs(i + 1)
                cur.pop()

        dfs(0)
        return res