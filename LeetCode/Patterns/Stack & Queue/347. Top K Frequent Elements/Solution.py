import heapq as h
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        s=[]
        for i,j in d.items():
            h.heappush(s,(j,i))
    
            if (len(s)>k):
                h.heappop(s)
        a=[]
        for i in s:
            a.append(i[1])
        return a

        