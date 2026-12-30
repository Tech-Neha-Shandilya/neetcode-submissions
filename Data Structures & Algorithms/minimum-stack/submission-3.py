class MinStack:

    def __init__(self):
        self.l=[]
        

    def push(self, val: int) -> None:
        self.l.append(val)

        

    def pop(self) -> None:
        if len(self.l)!=0:
            self.l.pop()
        

    def top(self) -> int:
        if len(self.l)!=0:
            return self.l[-1]
        

    def getMin(self) -> int:
        if len(self.l)!=0:
            temp=min(self.l)
            return temp[0]
        
