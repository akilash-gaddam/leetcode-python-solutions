class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        d={}
        for i in range(1,n+1):
            d[i]=[0,0]
        for i in trust:
            d[i[0]][0] +=1
            d[i[1]][1] +=1
        for i,j in d.items():
            if j[0] == 0 and j[1] == n-1:
                return i
        return -1
        

        