class Solution:
    def evalRPN(self, tokens) -> int:
        result=1
        signs=['+','*','-','/']
        stack_list=[]
        for t in tokens:
            if t not in signs:
                stack_list.append(t)
            else:
                if t=='+':
                    if len(stack_list)==2:
                        result=int(stack_list[-1])+int(stack_list[-2])
                        stack_list.pop()
                        stack_list.pop()
                    else:
                        result+=int(stack_list[-1])
                        stack_list.pop()
                if t=='*':
                    if len(stack_list)==2:
                        result=int(stack_list[-1])*int(stack_list[-2])
                        stack_list.pop()
                        stack_list.pop()
                    else:
                        result*=int(stack_list[-1])
                        stack_list.pop()
                if t=='-':
                    if len(stack_list)==2:
                        result=int(stack_list[-2])-int(stack_list[-1])
                        stack_list.pop()
                        stack_list.pop()
                    else:
                        result-=int(stack_list[-1])
                        stack_list.pop()
        return result