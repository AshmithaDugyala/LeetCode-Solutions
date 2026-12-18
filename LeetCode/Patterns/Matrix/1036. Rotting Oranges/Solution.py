class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m=len(grid)
        n=len(grid[0])
        q=[]
        fresh=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    q.append([i,j])
                elif grid[i][j]==1:
                    fresh+=1
        time=0
        directions=[[0,-1],[-1,0],[0,1],[1,0]]
        while q and fresh>0:
            size=len(q)
            for i in range(size):
                r,c=q.pop(0)
                for dr,dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if nr>=0 and nr<m and nc>=0 and nc<n and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        q.append([nr,nc])
            time+=1
        if fresh==0:
            return time
        else:
            return -1
