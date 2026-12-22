class Solution(object):
    def maximumSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        i=0
        a=0
        j=0
        maxx=0
        while i<len(nums):
            a+=nums[i]
            if i-j+1==k:
                if len(set(nums[j:i+1])) == k:
                    maxx=max(maxx,a)
                a-=nums[j]
                j+=1
            i+=1
        return maxx
