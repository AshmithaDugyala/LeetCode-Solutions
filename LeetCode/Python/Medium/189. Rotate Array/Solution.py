class Solution(object):
    def rotate(self, nums, k):
        """
        n=len(nums)
        k%=n
        nums[:] = nums[-k:] + nums[:-k]"""
        def reverse(nums,s,e):
            while(s<e):
                nums[s],nums[e]=nums[e],nums[s]
                s+=1
                e-=1
        n=len(nums)
        k=k%n
        reverse(nums,0,n-k-1)
        reverse(nums,n-k,n-1)
        reverse(nums,0,n-1)
        return nums
