from collections import deque
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source == destination and edges == []:
            return True
        if edges == []:
            return False
        queue=deque()
        queue.append(source)
        visited=set()
        d={}
        for i in edges:
            if i[0] in d:
                d[i[0]].append(i[1])
            else:
                d[i[0]]=[i[1]]
            if i[1] in d:
                d[i[1]].append(i[0])
            else:
                d[i[1]]=[i[0]]
        while queue:
            node=queue.popleft()
            if node == destination:
                return True
            for i in d[node]:
                if i not in visited:
                    queue.append(i)
                    visited.add(i)
        return False

        