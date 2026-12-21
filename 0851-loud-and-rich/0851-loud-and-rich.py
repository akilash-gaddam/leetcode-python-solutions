class Solution:
    def loudAndRich(self, richer: list[list[int]], quiet: list[int]) -> list[int]:
        n=len(quiet)
        edge={i:[] for i in range(n)}
        indegree=[0]*n
        for i in richer:
            edge[i[0]].append(i[1])
            indegree[i[1]] +=1
        # print(indegree)
        res=[0]*n
        for i in range(n):
            res[i] = i
        queue=[i for i in range(n) if indegree[i] == 0]
        while queue:
            node=queue.pop(0)
            for i in edge[node]:
                if quiet[res[node]] < quiet[res[i]]:
                    res[i]= res[node]
                indegree[i]-=1
                if indegree[i] == 0:
                    queue.append(i)
        return res


        