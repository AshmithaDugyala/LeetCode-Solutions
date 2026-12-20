class Solution(object):
    def corpFlightBookings(self, bookings, n):
        """
        a=[0]*n
        for i in bookings:
            for j in range(i[0]-1,i[1]):
                a[j]+=i[2]
        return a"""
class Solution(object):
    def corpFlightBookings(self, bookings, n):
        a = [0] * n
        for i in bookings:
            start = i[0] - 1
            end = i[1] - 1
            seats = i[2]
            a[start] += seats
            if end + 1 < n:
                a[end+1] -= seats
        for i in range(1, n):
            a[i] += a[i-1]
        return a