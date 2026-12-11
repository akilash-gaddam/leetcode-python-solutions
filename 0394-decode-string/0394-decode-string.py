class Solution:
    def decodeString(self, s: str) -> str:
        numstack=[]
        stack=[]
        n=""
        for i in s:
            if i.islower():
                # /+=i
                stack.append(i)
            elif i == "[":
                numstack.append(int(n))
                n=""
                stack.append(i)
            elif i == "]":
                s=""
                while stack and stack[-1]!="[":
                    s=stack.pop()+s
                stack.pop()
                stack.append(s*numstack.pop())
            else:
                n+=i
        
        return "".join(stack)
            

                 
        