class Solution:
    def evalRPN(self, tokens) -> int:
        signs=['+','*','-','/']
        stack_list=[]
        for t in tokens:
            if t not in signs:
                stack_list.append(int(t))
            else:
                if t=='+':
                        a=stack_list.pop()
                        b=stack_list.pop()
                        stack_list.append(a+b)
                if t=='-':
                        a=stack_list.pop()
                        b=stack_list.pop()
                        stack_list.append(a-b)
                if t=='*':
                        a=stack_list.pop()
                        b=stack_list.pop()
                        stack_list.append(a*b)
                if t=='/':
                        a=stack_list.pop()
                        b=stack_list.pop()
                        stack_list.append(int(a/b))
        res=stack_list.pop()
        return res

            