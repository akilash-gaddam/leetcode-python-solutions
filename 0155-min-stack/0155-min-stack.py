class MinStack:

    def __init__(self):
        self.stack=[]
        self.minimum = float('inf')
        self.minstack=[]

    def push(self, value: int) -> None:
        self.stack.append(value)
        if value <=self.minimum:
            self.minimum=value
            self.minstack.append(self.minimum)


    def pop(self) -> None:
        a=self.stack.pop()
        if a == self.minstack[-1]:
            self.minstack.pop()
            if self.minstack :
                self.minimum = self.minstack[-1]
            else:
                self.minimum=float("inf")
        # return a
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minstack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()