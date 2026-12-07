class Solution(object):
    def maxAbsoluteSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c=0
        maxx=0
        minn=0
        for i in range(len(nums)):
            c+=nums[i]
            maxx=max(maxx,c)
            minn=min(minn,c)
        return maxx-minn