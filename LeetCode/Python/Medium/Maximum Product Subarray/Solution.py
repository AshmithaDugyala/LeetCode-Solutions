class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxx=nums[0]
        p=1
        for i in range(len(nums)):
            p*=nums[i]
            maxx=max(maxx,p)
            
            if p<0 ans:
                p=1
        return maxx