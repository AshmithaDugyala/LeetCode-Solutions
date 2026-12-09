class Solution(object):
    def customSortString(self, order, s):
        """
        :type order: str
        :type s: str
        :rtype: str
        """
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        ans=""
        for i in order:
            if i in d:
                ans+=i*d[i]
                del d[i]
        for i in d:
            ans+=i*d[i]
        return ans
        
        