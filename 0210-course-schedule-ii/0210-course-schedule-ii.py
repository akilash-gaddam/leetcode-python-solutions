class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj={i:[] for i in range(numCourses)}
        for i in prerequisites:
            adj[i[1]].append(i[0])
        indegree={x:0 for x in range(numCourses)}
        for k,i in adj.items():
            for j in i:
                indegree[j] +=1
        queue=[x for x,y in indegree.items() if y == 0]
        res=[]
        while queue:
            node=queue.pop(0)
            res.append(node)
            for i in adj[node]:
                indegree[i]-=1
                if indegree[i] == 0:
                    queue.append(i)
        if len(res) == numCourses:
            return res
        return []
        
        