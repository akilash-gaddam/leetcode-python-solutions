class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}
        for i in range(1,len(edges)+2):
            d[i]=[]
        for i in edges:
            d[i[0]].append(i[1])
            d[i[1]].append(i[0])
        for i,j in d.items():
            if len(j) == len(edges):
                return i
        