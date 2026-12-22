class Solution(object):
    def longestOnes(self, nums, k):
        i = 0
        j = 0
        maxx = 0
        count = 0
        while i < len(nums):

            if nums[i] == 0:
                count += 1
            while count > k:
                if nums[j] == 0:
                    count -= 1
                j += 1
            maxx = max(maxx, i-j+1)
            i += 1
        return maxx
