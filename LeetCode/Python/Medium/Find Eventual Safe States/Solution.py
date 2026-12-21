class Solution(object):
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
        graph1={}
        indegree=[0]*len(graph)
        for i in range(len(graph)):
            graph1[i]=[]
        for i in range(len(graph)):
            for j in graph[i]:
                graph1[j].append(i)
                indegree[i]+=1
        q=[]
        for i in range(len(graph)):
            if indegree[i]==0:
                q.append(i)
        while q:
            data=q.pop(0)
            for i in graph1[data]:
                indegree[i]-=1
                if indegree[i]==0:
                    q.append(i)
        ans = []

        for i in range(len(graph)):
            if indegree[i] == 0:
                ans.append(i)

        return ans        

        
