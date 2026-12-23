class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)
      
        curr_max = nums[0]
        maxi = nums[0]

        curr_min = nums[0]
        mini = nums[0]

        for i in range(1,len(nums)):
            curr_max = max(nums[i],curr_max+nums[i])
            maxi = max(maxi,curr_max)

            curr_min = min(nums[i],curr_min+nums[i])
            mini = min(mini,curr_min)
        if maxi<0:
            return maxi
        return max(maxi,total-mini)