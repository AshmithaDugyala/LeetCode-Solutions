class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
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