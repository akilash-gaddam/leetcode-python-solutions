class Solution:
    def validStrings(self, n: int) -> List[str]:
        self.arr=[]
        self.generator(n,"",self.arr)
        return self.arr

    def generator(self,n,s,arr):
        if len(s) == n:
            arr.append(s)
            return
        self.generator(n,s+"1",self.arr)
        if not s or s[-1] != "0":
            self.generator(n,s+"0",self.arr)
    
        