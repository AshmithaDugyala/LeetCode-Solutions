class Solution(object):
    def corpFlightBookings(self, bookings, n):
        """
        :type bookings: List[List[int]]
        :type n: int
        :rtype: List[int]
        """
        a=[0]*n
        for i in bookings:
            for j in range(i[0]-1,i[1]):
                a[j]+=i[2]
        return a