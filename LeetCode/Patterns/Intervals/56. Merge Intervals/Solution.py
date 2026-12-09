class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort()
        l=[]
        for i in intervals:
            if not l or l[-1][1]<i[0]:
                  l.append(i)
            else:
                l[-1][1] = max(l[-1][1], i[1])
        return l
                