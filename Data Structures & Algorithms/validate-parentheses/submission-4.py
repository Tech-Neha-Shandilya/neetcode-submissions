class Solution:
    def isValid(self, chars: str) -> bool:
        stack_list=[]
        brackets={
            '[':']',
            '{':'}',
            '(':')'
        }
        result=True
        for ch in chars:
            if ch in brackets.keys():
                stack_list.append(ch)
            else:
                if len(stack_list)==0:
                    result=False
                    return result
                else:
                    val=stack_list.pop()
                    if brackets[val]!=ch:
                        result=False
                        return result
                    else:
                        continue
        if len(stack_list)!=0:
            return False
        else:
            return True

                    

                



        