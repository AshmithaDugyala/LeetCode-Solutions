
class Solution(object):
    def maxSubArray(self, nums):
        maxx = nums[0]
        a = 0

        if len(nums) == 1:
            return nums[0]

        for i in range(len(nums)):
            a += nums[i]
            maxx = max(maxx, a)

            if a < 0:
                a = 0

        return maxx
