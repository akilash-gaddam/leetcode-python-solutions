class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        arr=set(range(len(isConnected)))
        count=0
        while arr:
            start=arr.pop()
            visited=[]
            count+=1
            visited.append(start)
            while visited:
                node=visited.pop(0)
                for i in list(arr):
                    if isConnected[node][i] == 1:
                        visited.append(i)
                        arr.remove(i)
        return count
        
        