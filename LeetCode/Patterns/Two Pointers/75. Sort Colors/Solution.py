class Solution(object):
    def sortColors(self, nums):
        """
        j=len(nums)-1
        i=0
        k=0
        while(k<=j):
            if nums[k]==0:
                nums[i],nums[k]=nums[k],nums[i]
                i+=1
                k+=1
            elif nums[k]==1:
                k+=1
            else:
                nums[k],nums[j]=nums[j],nums[k]
                j-=1"""
        n=[0]*300
        j=0
        for i in nums:
            n[i]+=1
        for i in range(0,len(n)):
            while n[i]!=0:
                nums[j]=i
                j+=1
                n[i]-=1
        
                