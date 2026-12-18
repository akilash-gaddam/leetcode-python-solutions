class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        visited=[0]*len(rooms)
        queue=[]
        queue.append(0)
        visited[0]=1
        while queue:
            room_index=queue.pop(0)
            node=rooms[room_index]
            for i in node:
                if visited[i] == 0:
                    visited[i]=1
                    queue.append(i)
        for i in range(len(rooms)):
            if visited[i] == 0:
                return False
        return True

        