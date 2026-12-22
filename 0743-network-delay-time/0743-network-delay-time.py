import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        d={i:[] for i in range(1,n+1)}
        for i,j,l in times:
            d[i].append([j,l])
        # print(d)
        result=[float("inf")]*n
        result[k-1]=0
        q=[[0,k]]
        while q:
            min_time,node=heapq.heappop(q)
            # print(result[node-1])
            # print(min_time)
            result[node-1]= min(result[node-1],min_time)
            for vertex,timetaken in d[node]:
                total=timetaken+min_time
                if total < result[vertex-1]:
                    result[vertex-1]=timetaken+min_time
                    heapq.heappush(q,[timetaken+min_time,vertex])
        res=max(result)
        if res != float("inf"):
            return res
        return -1

        