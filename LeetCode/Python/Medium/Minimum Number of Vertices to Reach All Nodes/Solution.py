class Solution(object):
    def findSmallestSetOfVertices(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        freq=[0]*n
        for i in range(len(edges)):
            freq[edges[i][1]]+=1
        a=[]
        for i in range(n):
            if freq[i]==0:
                a.append(i)
        return a
