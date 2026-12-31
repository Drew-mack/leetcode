
# https://leetcode.com/problems/evaluate-reverse-polish-notation/
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        stack = []
        total = 0
        for i, token in enumerate(tokens): 
            if token == '+' or token == '-' or token == '/' or token == '*':
                second_num = stack.pop()
                first_num = stack.pop()
                if token == '+':
                    total = first_num + second_num
                elif token == '-':
                    total = first_num - second_num
                elif token == '/':
                    total = int(first_num / second_num)
                elif token == '*':
                    total = first_num * second_num
                stack.append(total)
            else:
                stack.append(int(token))

            if i == len(tokens) - 1:
                return total
