class Solution(object):
    def maximumSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        i=1
        a=nums[0]
        j=0
        maxx=0
        while i<len(nums) and i>0 and nums[i-1]!=nums[i]:
            a+=nums[i]
            if i-j+1==k:
                maxx=max(maxx,a)
                a-=nums[j]
                j+=1
            i+=1
        i
        return maxx
