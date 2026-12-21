class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        graph = {}
        indegree = [0] * numCourses
        for i in range(numCourses):
            graph[i] = []
        for u, v in prerequisites:
            graph[v].append(u)
            indegree[u] += 1
        q = []
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        count = 0
        while q:
            node = q.pop(0)
            count += 1
            for i in graph[node]:
                indegree[i] -= 1
                if indegree[i] == 0:
                    q.append(i)
        return count == numCourses"""
        graph={}
        indegree=[0]*numCourses
        for i in range(numCourses):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
            indegree[u]+=1
        q=[]
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        count=0
        while q:
            node=q.pop(0)
            count+=1
            for i in graph[node]:
                indegree[i]-=1
                if indegree[i]==0:
                    q.append(i)
        return numCourses==count