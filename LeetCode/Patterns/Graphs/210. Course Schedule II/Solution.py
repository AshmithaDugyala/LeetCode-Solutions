class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        graph={}
        indegree=[0]*numCourses
        for i in range(numCourses):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
            indegree[u]+=1
        q=[]
        ans=[]
        for i in range(len(indegree)):
            if indegree[i]==0:
                q.append(i)
        while q:
            data=q.pop(0)
            ans.append(data)
            for i in graph[data]:
                indegree[i]-=1
                if indegree[i]==0:
                    q.append(i)
        if len(ans)==numCourses:
            return ans
        return []