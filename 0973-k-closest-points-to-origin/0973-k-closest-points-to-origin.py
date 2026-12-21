class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        d=[]
        for i,j in points:
            d.append([i*i+j*j,[i,j]])
        d.sort()
        res=[]
        for i in range(k):
            res.append(d[i][1])
        return res       