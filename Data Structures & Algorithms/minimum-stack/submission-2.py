class MinStack:

    def __init__(self):
        
        # Constructur
        self.stack =  []

    
    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        return self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        # min does it for us
        return min(self.stack)
