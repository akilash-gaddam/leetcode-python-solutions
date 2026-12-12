import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        l=list((value,key) for key,value in d.items())
        heapq.heapify_max(l)
        a=[]
        for i in range(k):
            a.append(heapq.heappop_max(l)[1])
        return a        