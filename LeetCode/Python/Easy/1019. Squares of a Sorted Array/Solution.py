class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        c=[]
        for i in range(len(nums)):
            c.append(nums[i]*nums[i])
        c.sort()
        return c   