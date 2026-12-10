class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        i=0
        j=0
        a=0
        maxx=float('-inf')
        while(i<len(nums)):
            a+=nums[i]
            if (i-j+1)==k:
                maxx=max(maxx,a)
                a-=nums[j]
                j+=1
            i+=1
        return maxx/k