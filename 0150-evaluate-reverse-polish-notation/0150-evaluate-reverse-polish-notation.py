class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for i in tokens:
            if i in {"+","-","*","/"}:
                f=stack.pop()
                s=stack.pop()
                if i=="+":
                    stack.append(s+f)
                elif i == "-":
                    stack.append(s-f)
                elif i == "*":
                    stack.append(s*f)
                elif i == "/":
                    stack.append(int(s/f))
            else:
                stack.append(int(i))    
        return stack[0]
        