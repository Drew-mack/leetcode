
# https://leetcode.com/problems/valid-parentheses/
class Solution:
    def isValid(self, s: str) -> bool:
        match = {'(': ')', '[': ']', '{': '}'}
        stack = []
        for i in range(len(s)):
            if s[i] == '(' or s[i] == '[' or s[i] == '{':
                stack.append(s[i])
            else:
                if len(stack) < 1 or match[stack.pop()] != s[i]:
                    return False
        return len(stack) == 0