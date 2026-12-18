class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        d={}
        arr=[]
        for i in edges:
            d[i[1]] = [0,0]
        for i in edges:
            if i[0] not in d and i[0] not in arr:
                arr.append(i[0])

        return arr

        
        