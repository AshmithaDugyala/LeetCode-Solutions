class Solution(object):
    def carPooling(self, trips, capacity):
        """
        :type trips: List[List[int]]
        :type capacity: int
        :rtype: bool
        """
        a=0
        for i in trips:
            a+=i[0]
        return a==capacity