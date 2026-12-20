class Solution(object):
    def carPooling(self, trips, capacity):
        """
        :type trips: List[List[int]]
        :type capacity: int
        :rtype: bool
        """
        a=[0]*1001
        for i in trips:
            passengers=i[0]
            start=i[1]
            end=i[2]
            a[start]+=passengers
            a[end]-=passengers
        count=0
        for i in range(1001):
            count+=a[i]
            if count>capacity:
                return False
        return True