import heapq as h
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        s=[]
        for i in nums:
            h.heappush(s,i)
            if (len(s)>k):
                h.heappop(s)
        return s[0]
