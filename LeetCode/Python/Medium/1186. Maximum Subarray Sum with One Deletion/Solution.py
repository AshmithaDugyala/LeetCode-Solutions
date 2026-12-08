class Solution(object):
    def maximumSum(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        c=arr[0]
        d=0
        maxx=arr[0]
        for i in range(1,len(arr)):
            d=max(c,d+arr[i])
            c=max(arr[i],c+arr[i])
            maxx=max(maxx,d,c)
        return maxx
