class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
       
        q=[0]
        v=[0]
        while q:
            data=q.pop(0)
            print(data)
            for i in rooms[data]:
                if i not in v:
                    v.append(i)
                    q.append(i)
        return len(v)==len(rooms)
