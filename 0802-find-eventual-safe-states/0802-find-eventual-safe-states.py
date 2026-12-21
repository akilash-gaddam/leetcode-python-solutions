class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        revgraph={i:[] for i in range(len(graph))}
        for i,j in enumerate(graph):
            for k in j:
                revgraph[k].append(i)
        indegree={i:0 for i in range(len(graph))}
        for i,j in revgraph.items():
            for k in j:
                indegree[k]+=1
        result=[]
        queue=[x for x,y in indegree.items() if y == 0]

        while queue:
            node=queue.pop(0)
            result.append(node)
            for i in revgraph[node]:
                indegree[i] -=1
                if indegree[i] == 0:
                    queue.append(i)
        return sorted(result)
