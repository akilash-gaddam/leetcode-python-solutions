class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stacks=[]
        stackp=[]
        for i in s:
            if i != "#":
                stacks.append(i)
            elif i=="#":
                if len(stacks)>=1:
                    stacks.pop()
        for i in t:
            if i != "#":
                stackp.append(i)
            elif i=="#":
                if len(stackp)>=1:
                    stackp.pop()
        return  stacks==stackp
        