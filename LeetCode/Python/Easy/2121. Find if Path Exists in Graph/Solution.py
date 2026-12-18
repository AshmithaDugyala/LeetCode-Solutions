class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        graph={}
        for i in range(n):
            graph[i]=[]
        for i in range(len(edges)):
            graph[edges[i][0]].append(edges[i][1])
            graph[edges[i][1]].append(edges[i][0])
        def BFS(start):
            q=[]
            v=[]
            q.append(start)
            v.append(start)
            while q:
                data=q.pop(0)
                print(data)
                for i in graph[data]:
                    if i not in v:
                        v.append(i)
                        q.append(i)
            if v[0]==source and v[-1]==destination:
                return True
            else:
                return False
        return BFS(source)