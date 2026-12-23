class Solution:
    def pivotArray(self, nums, pivot):
        small = []
        equal = []
        large = []
        for i in nums:
            if i < pivot:
                small.append(i)
            elif i == pivot:
                equal.append(i)
            else:
                large.append(i)
        return small + equal + large