class MinStack:

    def __init__(self):
        self.l = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.l.append(val)
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self) -> None:
        if self.l:
            self.l.pop()
            self.min_stack.pop()

    def top(self) -> int:
        if self.l:
            return self.l[-1]

    def getMin(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
