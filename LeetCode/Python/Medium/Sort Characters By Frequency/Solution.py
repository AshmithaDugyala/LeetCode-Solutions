class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        a=sorted(d,key=d.get,reverse=True)
        ans=""
        for i in a:
            ans+=i*d[i]
        return ans
