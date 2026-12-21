class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        a=[]
        for i in nums:
            if i!=val:
                a.append(i)
        for i in range(len(a)):
            nums[i] = a[i]
        return len(a)