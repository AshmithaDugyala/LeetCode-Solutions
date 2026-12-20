class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        a=[0]*n
        for i in bookings:
            for j in range(i[0]-1,i[1]):
                a[j]+=i[2]
        return a