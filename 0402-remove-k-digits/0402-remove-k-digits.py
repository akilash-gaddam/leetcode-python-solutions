class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack=[]

        if len(num) == k:
            return "0"
        c=k
        for i in num:
            while stack and stack[-1]>i and c>0:
                stack.pop()
                c-=1
            stack.append(i)
        while c!=0:
            stack.pop()
            c-=1
        res="".join(stack).lstrip("0")
        if res:
            return res
        return "0"
        