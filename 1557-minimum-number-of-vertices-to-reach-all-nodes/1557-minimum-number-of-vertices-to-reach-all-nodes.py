class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        d={}
        arr=[0]*n
        for i,j in edges:
            arr[j] = 1
        return [i for i in range(n) if arr[i] == 0]

        
        