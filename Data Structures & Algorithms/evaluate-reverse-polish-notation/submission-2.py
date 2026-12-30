class Solution:
    def evalRPN(self, tokens) -> int:
        signs = {'+', '*', '-', '/'}
        stack_list = []
        for t in tokens:
            if t not in signs:
                stack_list.append(int(t))
            else:
                b = stack_list.pop()  # Right operand (top of stack)
                a = stack_list.pop()  # Left operand (second from top)
                if t == '+':
                    stack_list.append(a + b)
                elif t == '-':
                    stack_list.append(a - b)
                elif t == '*':
                    stack_list.append(a * b)
                elif t == '/':
                    stack_list.append(int(a / b))
        return stack_list.pop()
