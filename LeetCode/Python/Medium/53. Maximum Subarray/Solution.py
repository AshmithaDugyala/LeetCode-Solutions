class Solution(object):
    def maxSubArray(self, nums):
        maxx=0
        a=0
        if len(nums)==1:
            return nums[0]
        for i in range(len(nums)):
            a+=nums[i]
            if a<0:
                maxx=max(maxx,a)
                a=0
            maxx=max(maxx,a)
        return maxx